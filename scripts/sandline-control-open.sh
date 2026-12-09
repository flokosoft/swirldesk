#!/usr/bin/env bash
set -u
ROOT="$HOME/.config/swirldesk"
if ! python3 -c 'import gi; gi.require_version("Gtk", "3.0"); from gi.repository import Gtk' 2>/dev/null; then
    notify-send 'SANDLINE' 'GTK nicht verfügbar; verwende Standardmenü.' || true
    exec "$ROOT/scripts/control-center-fallback.sh"
fi
exec python3 "$ROOT/scripts/sandline-control.py"
