#!/usr/bin/env bash
set -u
ROOT="$HOME/.config/swirldesk"
THEME="$(cat "$ROOT/state/current_theme_name" 2>/dev/null || true)"
BRAND=SANDLINE
[[ "$THEME" == swirldesk-tseries ]] && BRAND=T-SERIES
if ! python3 -c 'import gi; gi.require_version("Gtk", "3.0"); from gi.repository import Gtk' 2>/dev/null; then
    notify-send "$BRAND" 'GTK nicht verfügbar; verwende Standardmenü.' || true
    exec "$ROOT/scripts/control-center-fallback.sh"
fi
exec python3 "$ROOT/scripts/sandline-control.py"
