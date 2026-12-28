#!/usr/bin/env python3
"""Unprivileged writer for one explicitly provisioned machine-wide preference."""
import argparse
import fcntl
import os
from pathlib import Path
import stat
import sys

PREFERENCE = Path('/var/lib/swirldesk-greet/theme')
THEMES = ('field', 'matrix', 'debian', 'graphite', 'sandline', 'tseries', 'flightdeck')


def desktop_theme():
    try:
        name = (Path.home()/'.config/swirldesk/state/current_theme_name').read_text().strip()
    except OSError:
        return 'field'
    return name[10:] if name.startswith('swirldesk-') and name[10:] in THEMES else 'field'


def parse(raw):
    for mode in ('auto', 'fixed'):
        for theme in THEMES:
            if raw == f'{mode}:{theme}\n'.encode():
                return mode, theme
    return 'auto', 'field'


def preference(action, path=PREFERENCE):
    if os.getuid() == 0:
        raise PermissionError('Run as desktop user, not root')
    flags = os.O_NOFOLLOW | os.O_NONBLOCK | (os.O_RDONLY if action == 'status' else os.O_RDWR)
    with os.fdopen(os.open(path, flags), 'rb' if action == 'status' else 'r+b', buffering=0) as f:
        st = os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode) or st.st_uid != os.getuid() or st.st_nlink != 1:
            raise PermissionError('Preference belongs to another account or is not a regular file')
        fcntl.flock(f, (fcntl.LOCK_SH if action == 'status' else fcntl.LOCK_EX) | fcntl.LOCK_NB)
        mode, theme = parse(f.read(64))
        if action == 'status':
            return f'{mode}:{theme}'
        if action == 'sync' and mode == 'fixed':
            return f'{mode}:{theme}'
        if action in ('auto', 'sync'):
            mode, theme = 'auto', desktop_theme()
        elif action in THEMES:
            mode, theme = 'fixed', action
        else:
            raise ValueError('Unknown action')
        value = f'{mode}:{theme}'
        f.seek(0)
        f.write((value+'\n').encode())
        f.truncate()
        return value


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=('status', 'sync', 'auto', *THEMES))
    a = p.parse_args()
    try:
        print(preference(a.action))
    except FileNotFoundError:
        if a.action == 'sync':
            return 0
        print('Login theme not installed. Run scripts/greet-theme-install.sh install first.', file=sys.stderr)
        return 1
    except (OSError, ValueError) as exc:
        print(f'Login theme: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
