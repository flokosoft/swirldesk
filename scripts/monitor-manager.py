#!/usr/bin/env python3
"""SwirlDesk native monitor manager. No configuration writes."""
import argparse
import fcntl
import json
import logging
from logging.handlers import RotatingFileHandler
import os
from pathlib import Path
import select
import socket
import subprocess
import time

ROOT = Path.home() / '.config/swirldesk'
PROFILE = Path.home() / '.config/hypr/swirldesk-dock.json'
LEFT = RIGHT = ''
INTERNAL = 'eDP-1'
RECOVERABLE = (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError)
LOGGER = logging.getLogger('swirldesk-monitor')
LOGGER.addHandler(logging.NullHandler())
LOGGER.propagate = False
RETRY_DELAY = 2.0
RECONNECT_LIMIT = 30.0
DOCK_LAYOUT = {'laptop': (1920, 1200, 1920, 1080), 'left': (1920, 1080, 0, 0),
               'right': (1920, 1080, 1920, 0)}

def load_profile():
    global LEFT, RIGHT, INTERNAL, DOCK_LAYOUT
    if not PROFILE.is_file():
        return False
    data = json.loads(PROFILE.read_text())
    if not isinstance(data, dict):
        raise ValueError('Dockprofil muss ein JSON-Objekt sein')
    LEFT, RIGHT = data['left'], data['right']
    if not all(isinstance(v, str) and v for v in (LEFT, RIGHT)) or LEFT == RIGHT:
        raise ValueError('Ungültige Monitorbeschreibungen')
    # Optional machine-specific dimensions/coordinates (width,height,x,y).
    # The v0.2 profile containing only left/right remains compatible.
    internal = data.get('internal', 'eDP-1')
    if not isinstance(internal, str) or not internal.startswith('eDP-') or not internal[4:].isdigit():
        raise ValueError('Ungültiger interner Anschluss')
    raw = data.get('dock_layout', {'laptop': (1920, 1200, 1920, 1080), 'left': (1920, 1080, 0, 0), 'right': (1920, 1080, 1920, 0)})
    if not isinstance(raw, dict) or set(raw) != {'laptop','left','right'}:
        raise ValueError('dock_layout benötigt laptop, left und right')
    for value in raw.values():
        if (not isinstance(value, (list, tuple)) or len(value) != 4 or
                any(type(v) is not int for v in value) or min(value[:2]) <= 0):
            raise ValueError('Ungültige Layout-Geometrie')
    INTERNAL = internal
    DOCK_LAYOUT = {r: tuple(v) for r, v in raw.items()}
    return True


def log(msg):
    LOGGER.info(msg)
    try:
        print('[swirldesk-monitor 0.4] ' + msg, flush=True)
    except OSError:
        pass  # A closed session stdout must not terminate the watcher.


def setup_log():
    directory = Path.home() / '.local/state/swirldesk'
    directory.mkdir(parents=True, exist_ok=True)
    handler = RotatingFileHandler(directory / 'monitor-manager.log', maxBytes=512 * 1024,
                                  backupCount=2, encoding='utf-8')
    handler.setFormatter(logging.Formatter('%(asctime)s %(message)s'))
    LOGGER.addHandler(handler)
    LOGGER.setLevel(logging.INFO)


def ctl(*args):
    return subprocess.check_output(['hyprctl', *args], text=True, timeout=5).strip()


def read(kind):
    data = json.loads(ctl('-j', kind))
    if not isinstance(data, list):
        raise ValueError(f'Ungültige Antwort: {kind}')
    return data


def command(*args):
    result = ctl(*args)
    if result != 'ok':
        raise RuntimeError(f'{args}: {result}')


def topology(monitors):
    by_role = {}
    for m in monitors:
        role = ('laptop' if m['name'] == INTERNAL else
                'left' if m.get('description') == LEFT else
                'right' if m.get('description') == RIGHT else None)
        if role is None or role in by_role:
            return None, {}
        by_role[role] = m
    roles = set(by_role)
    if roles == {'laptop'}:
        return 'mobile', by_role
    if roles == {'laptop', 'left', 'right'}:
        return 'dock', by_role
    return None, {}


def signature(monitors):
    return tuple(sorted((m['name'], m.get('description', '')) for m in monitors))


def desired(mode):
    return DOCK_LAYOUT.copy() if mode == 'dock' else {'laptop': (*DOCK_LAYOUT['laptop'][:2], 0, 0)}


def matches(m, d):
    return (m['width'], m['height'], m['x'], m['y']) == d and m['scale'] == 1 and m.get('transform', 0) == 0


def layout(mode, roles):
    # External positions are already loaded from the proven native configuration.
    # Do not silently overwrite a different external layout.
    for role, d in desired(mode).items():
        if role != 'laptop' and not matches(roles[role], d):
            raise RuntimeError(f'{role}: externe Position unerwartet; keine Änderung')
    target = desired(mode)['laptop']
    if matches(roles['laptop'], target):
        return False
    w, h, x, y = target
    command('keyword', 'monitor', f'{INTERNAL},{w}x{h}@60,{x}x{y},1')
    for _ in range(8):
        time.sleep(.5)
        current, current_roles = topology(read('monitors'))
        if current != mode or any(current_roles[r]['name'] != roles[r]['name'] for r in roles):
            raise RuntimeError('Topologie hat sich während der Änderung verändert')
        if all(matches(current_roles[r], d) for r, d in desired(mode).items()):
            log(f'{INTERNAL} bestätigt: {x}x{y}')
            return True
    raise RuntimeError('Monitoränderung nicht bestätigt')


def snapshot(workspaces, roles):
    reverse = {m['name']: r for r, m in roles.items()}
    return {w['id']: reverse[w['monitor']] for w in workspaces
            if 1 <= w['id'] <= 8 and w['monitor'] in reverse}


def workspace_plan(mode, roles, saved):
    # Only 9/10 are bound by rules. 1–8 remain freely movable.
    reserved = {9: 'left' if mode == 'dock' else 'laptop', 10: 'laptop'}
    targets = {**(saved if mode == 'dock' else {}), **reserved}
    return ({i: roles[r]['name'] for i, r in reserved.items()},
            {i: roles[r]['name'] for i, r in targets.items() if r in roles})


def workspaces(mode, roles, saved):
    reserved, targets = workspace_plan(mode, roles, saved)
    for ws, monitor in reserved.items():
        command('keyword', 'workspace', f'{ws},monitor:{monitor}')
    existing = {w['id']: w['monitor'] for w in read('workspaces')}
    for ws, monitor in targets.items():
        if ws in existing and existing[ws] != monitor:
            command('dispatch', 'moveworkspacetomonitor', f'{ws} {monitor}')
    # Empty workspaces can disappear naturally; do not create or focus them.
    existing = {w['id']: w['monitor'] for w in read('workspaces')}
    for ws, monitor in targets.items():
        if ws in existing and existing[ws] != monitor:
            raise RuntimeError(f'Workspace {ws}: Ziel {monitor} nicht bestätigt')
    log('Workspace-Ziele geprüft: ' + ', '.join(f'{i}={m}' for i, m in reserved.items()))


def refresh_visual():
    state = ROOT / 'state'
    theme = (state / 'current_theme_name').read_text().strip()
    cached = state / 'current_wallpaper'
    wallpaper = cached.read_text().strip() if cached.is_file() else ''
    active = (state / 'current_theme').resolve()
    if active != (ROOT / 'themes' / theme).resolve():
        raise RuntimeError('Themewechsel läuft oder Theme-State widersprüchlich; kein Restore')
    matrix = ROOT / 'themes/swirldesk-matrix'
    pref = state / 'matrix_visual_profile'
    profile = pref.read_text().strip() if pref.is_file() else 'code-rain'
    expected = {'clean': 'matrix-clean.png', 'code-rain': 'matrix-code.png', 'construct': 'matrix-construct.png'}.get(profile)
    hook = matrix / 'visual/profile.sh'
    if theme == 'swirldesk-matrix' and expected and wallpaper == str(matrix / 'wallpapers' / expected) and hook.is_file():
        cmd = ['bash', str(hook), '--quiet', '--restore']
    elif wallpaper and Path(wallpaper).is_file():
        # FIELD and all other themes: keep current image, no profile/lockscreen rewrite.
        cmd = ['bash', str(ROOT / 'scripts/wallpaper-restore.sh')]
    else:
        log('Kein gültiges gespeichertes Wallpaper; Restore übersprungen')
        return
    subprocess.run(cmd, check=True, timeout=15, stdin=subprocess.DEVNULL)
    log(f'Wallpaper-Restore angefordert: {theme}')


def refresh_waybar(ensure=False):
    result = subprocess.run(['python3', str(ROOT / 'scripts/waybar-restart.py'), 'ensure' if ensure else 'restart'],
                            timeout=35, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError((result.stdout + result.stderr).strip() or f'Waybar helper exit {result.returncode}')
    log('Waybar-Prozessprüfung erfolgreich')


class WatchState:
    def __init__(self):
        self.last = self.candidate = None
        self.since = time.monotonic()
        self.saved = {}
        self.pending_reload = self.topology_changed = self.ready = False
        self.retry_at = 0.0
        self.visual_attempts = self.bar_attempts = 0
        self.visual_pending = self.bar_pending = False
        self.bar_force_restart = False
        self.visual_at = self.bar_at = 0.0

    def event(self, event):
        if event.startswith((b'monitoradded>>', b'monitoraddedv2>>', b'monitorremoved>>', b'monitorremovedv2>>', b'configreloaded>>')):
            self.since = time.monotonic()
            self.ready = False
            if event.startswith(b'configreloaded>>'):
                self.pending_reload = True

    def tick(self):
        now = time.monotonic()
        if now < self.retry_at:
            return
        try:
            monitors = read('monitors')
            sig = signature(monitors)
            if self.last is not None and sig != self.last:
                self.topology_changed = True
            if sig != self.candidate:
                self.candidate, self.since, self.ready = sig, now, False
            if now - self.since < 1.5:
                return
            mode, roles = topology(monitors)
            if mode is None:
                if not self.ready:
                    log('Unbekannte/teilweise Topologie; keine Änderung')
                    self.ready = True
                return
            changed = sig != self.last
            if changed or self.pending_reload or not self.ready or self.topology_changed:
                moved = layout(mode, roles)
                workspaces(mode, roles, self.saved if changed and self.last is not None else {})
                initial = self.last is None
                if self.topology_changed or moved:
                    self.visual_pending, self.visual_attempts, self.visual_at = True, 0, 0.0
                if self.topology_changed:
                    self.bar_pending, self.bar_attempts, self.bar_at = True, 0, 0.0
                    self.bar_force_restart = True
                # Record confirmed layout before independent UI operations.
                self.last, self.pending_reload, self.ready = sig, False, True
                self.topology_changed = False
                log(f'{mode.upper()} bestätigt')
                if initial:
                    # ui-start uses the same lock; do not restart an existing bar.
                    self.bar_pending, self.bar_attempts, self.bar_at = True, 0, 0.0
            if mode == 'dock':
                self.saved.update(snapshot(read('workspaces'), roles))
        except RECOVERABLE as exc:
            self.ready = False
            self.retry_at = time.monotonic() + RETRY_DELAY
            log(f'Vorübergehender Monitor-/IPC-Fehler: {exc}; erneute Prüfung')
            return
        if not (self.visual_pending or self.bar_pending):
            return
        # Recheck the topology before performing potentially slow UI operations.
        try:
            if signature(read('monitors')) != sig:
                self.ready = False
                return
        except RECOVERABLE as exc:
            self.ready = False
            self.retry_at = time.monotonic() + RETRY_DELAY
            log(f'IPC-Prüfung vor UI-Restore fehlgeschlagen: {exc}')
            return
        self.retry_ui()

    def retry_ui(self):
        now = time.monotonic()
        if self.visual_pending and now >= self.visual_at:
            self.visual_attempts += 1
            try:
                refresh_visual()
                self.visual_pending = False
            except RECOVERABLE as exc:
                self.visual_pending = self.visual_attempts < 3
                self.visual_at = time.monotonic() + 3
                log(f'Visual-Restore Versuch {self.visual_attempts}/3 fehlgeschlagen: {exc}')
        if self.bar_pending and time.monotonic() >= self.bar_at:
            self.bar_attempts += 1
            try:
                # Restart once on a real hotplug, then only ensure a process exists.
                force = self.bar_force_restart
                self.bar_force_restart = False
                refresh_waybar(ensure=not force)
                self.bar_pending = False
            except RECOVERABLE as exc:
                self.bar_pending = self.bar_attempts < 3
                self.bar_at = time.monotonic() + 3
                log(f'Waybar Versuch {self.bar_attempts}/3 fehlgeschlagen: {exc}')


def watch():
    runtime = Path(os.environ['XDG_RUNTIME_DIR'])
    instance = os.environ['HYPRLAND_INSTANCE_SIGNATURE']
    path = runtime / 'hypr' / instance / '.socket2.sock'
    state = WatchState()
    # Same lock as v0.1: never run both managers together.
    with open(runtime / f'swirldesk-monitor-test-{instance}.lock', 'a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        disconnected_since = time.monotonic()
        while True:
            try:
                with socket.socket(socket.AF_UNIX) as sock:
                    sock.settimeout(3)
                    sock.connect(str(path))
                    sock.settimeout(None)
                    log('Watcher aktiv; IPC verbunden; Strg+C beendet ihn.')
                    state.pending_reload, state.ready = True, False
                    state.since = time.monotonic()
                    buffer = b''
                    connected_at = time.monotonic()
                    while True:
                        readable, _, _ = select.select([sock], [], [], .6)
                        if readable:
                            chunk = sock.recv(65536)
                            if not chunk:
                                raise ConnectionError('Hyprland IPC geschlossen')
                            buffer += chunk
                            lines = buffer.split(b'\n')
                            buffer = lines.pop()
                            for event in lines:
                                state.event(event)
                        state.tick()
                        if time.monotonic() - connected_at >= 2:
                            disconnected_since = None
            except OSError as exc:
                now = time.monotonic()
                if disconnected_since is None:
                    disconnected_since = now
                if now - disconnected_since >= RECONNECT_LIMIT:
                    log(f'IPC seit {RECONNECT_LIMIT:.0f}s nicht erreichbar; Sitzung vermutlich beendet: {exc}')
                    return 1
                log(f'IPC-Verbindung verloren/nicht bereit: {exc}; neuer Versuch')
                time.sleep(RETRY_DELAY)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['watch', 'sync', 'visual'], default='watch', nargs='?')
    args = parser.parse_args()
    try:
        if args.mode == 'watch':
            setup_log()
            if not load_profile():
                log('Kein lokales Dockprofil; Monitorverwaltung inaktiv')
                return 0
            return watch()
        if args.mode == 'visual':
            refresh_visual()
            return 0
        if not load_profile():
            log('Kein lokales Dockprofil')
            return 1
        mode, roles = topology(read('monitors'))
        if mode is None:
            log('Unbekannte Topologie; keine Änderung')
            return 1
        layout(mode, roles)
        workspaces(mode, roles, {})
        refresh_visual()
        return 0
    except KeyboardInterrupt:
        log('Beendet')
        return 0
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as exc:
        log(f'Fehler: {exc}')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
