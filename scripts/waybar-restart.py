#!/usr/bin/env python3
"""Serialize Waybar startup/restart for the current Hyprland Wayland session."""
import argparse
import fcntl
import hashlib
import os
from pathlib import Path
import signal
import subprocess
import time


def session_pids(runtime, display):
    pids = []
    for path in Path('/proc').iterdir():
        if not path.name.isdecimal():
            continue
        try:
            if path.stat().st_uid != os.getuid() or (path / 'comm').read_text().strip() != 'waybar':
                continue
            env = (path / 'environ').read_bytes().split(b'\0')
            if os.fsencode('WAYLAND_DISPLAY=' + display) in env and os.fsencode('XDG_RUNTIME_DIR=' + runtime) in env:
                pids.append(int(path.name))
        except (OSError, ProcessLookupError):
            continue
    return pids


def stop(pid, runtime, display):
    # pidfd prevents signaling a recycled PID; recheck session after opening it.
    try:
        fd = os.pidfd_open(pid)
    except ProcessLookupError:
        return
    try:
        if pid in session_pids(runtime, display):
            signal.pidfd_send_signal(fd, signal.SIGTERM)
    except ProcessLookupError:
        pass
    finally:
        os.close(fd)


def restart(runtime, display, ensure=False):
    key = hashlib.sha256(os.fsencode(display)).hexdigest()[:16]
    with open(Path(runtime) / f'swirldesk-waybar-{key}.lock', 'a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        old = session_pids(runtime, display)
        if ensure and len(old) == 1:
            return
        for pid in old:
            stop(pid, runtime, display)
        deadline = time.monotonic() + 5
        while session_pids(runtime, display):
            if time.monotonic() >= deadline:
                raise RuntimeError('Alte Waybar noch aktiv; kein zweiter Prozess gestartet')
            time.sleep(.1)
        # Retry only when the child actually exited. Never spawn alongside a live one.
        for attempt in range(1, 4):
            with open(Path(runtime) / f'swirldesk-waybar-{key}.log', 'ab') as log:
                proc = subprocess.Popen(['waybar'], stdin=subprocess.DEVNULL, stdout=log,
                                        stderr=subprocess.STDOUT, start_new_session=True)
            time.sleep(2)
            if proc.poll() is None:
                return
            if attempt < 3:
                time.sleep(1)
                pids = session_pids(runtime, display)
                if len(pids) == 1:
                    return
                if pids:
                    raise RuntimeError('Weitere Waybar-Prozesse aktiv; kein zusätzlicher Start')
        raise RuntimeError(f'Waybar beendet ({proc.returncode}) nach 3 Versuchen; siehe Runtime-Log')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['ensure', 'restart'])
    args = parser.parse_args()
    try:
        runtime = os.environ['XDG_RUNTIME_DIR']
        display = os.environ['WAYLAND_DISPLAY']
        if not os.environ.get('HYPRLAND_INSTANCE_SIGNATURE') or not runtime or not display:
            raise RuntimeError('Keine Hyprland-Wayland-Sitzung')
        restart(runtime, display, ensure=args.mode == 'ensure')
    except (OSError, KeyError, RuntimeError) as exc:
        print(f'[swirldesk-waybar] {exc}', flush=True)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
