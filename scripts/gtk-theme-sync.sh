#!/usr/bin/env bash
# Sync only theme and appearance preferences; never edit private config files.
set -u
ROOT="$HOME/.config/swirldesk"
choice=$(cat "$ROOT/state/current_theme_name" 2>/dev/null) || exit 1
case "$choice" in swirldesk-field|swirldesk-matrix|swirldesk-debian|swirldesk-graphite|swirldesk-sandline|swirldesk-tseries|swirldesk-flightdeck) ;; *) exit 1;; esac
settings="$ROOT/themes/$choice/gtk/settings.ini"
name=$(sed -n 's/^gtk-theme-name=//p' "$settings" | head -n1)
[[ -n "$name" ]] || exit 1
command -v gsettings >/dev/null || exit 1
status=0
gsettings set org.gnome.desktop.interface gtk-theme "$name" || status=1
gsettings set org.gnome.desktop.interface color-scheme prefer-dark || status=1
exit "$status"
