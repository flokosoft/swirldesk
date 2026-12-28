#!/bin/sh
set -u
ROOT="$HOME/.config/swirldesk"
if ! current=$(python3 "$ROOT/scripts/greet-theme.py" status 2>&1); then
    notify-send 'SwirlDesk // GREET' "$current"
    exit 1
fi
choice=$(printf '%s\n' 'AUTO - Desktop-Theme' FIELD MATRIX DEBIAN GRAPHITE SANDLINE T-SERIES FLIGHTDECK | fuzzel --dmenu --prompt "Login ($current): " --width 44 --lines 8) || exit 0
case "$choice" in
    'AUTO - Desktop-Theme') theme=auto ;;
    FIELD) theme=field ;;
    MATRIX) theme=matrix ;;
    DEBIAN) theme=debian ;;
    GRAPHITE) theme=graphite ;;
    SANDLINE) theme=sandline ;;
    T-SERIES) theme=tseries ;;
    FLIGHTDECK) theme=flightdeck ;;
    *) exit 0 ;;
esac
if result=$(python3 "$ROOT/scripts/greet-theme.py" "$theme" 2>&1); then
    notify-send 'SwirlDesk // GREET' "Login: $result (naechster Greeter-Start)"
else
    notify-send 'SwirlDesk // GREET' "$result"
    exit 1
fi
