#!/usr/bin/env bash
set -u

theme=$(cat "$HOME/.config/swirldesk/state/current_theme_name" 2>/dev/null || true)
label=FIELD
case "$theme" in
    swirldesk-debian) label=DEBIAN ;;
    swirldesk-graphite) label=GRAPHITE ;;
    swirldesk-sandline) label=SANDLINE ;;
    swirldesk-flightdeck) label=FLIGHTDECK ;;
esac
prompt="$label CONTROL // "
lines=20
if [[ "$theme" == swirldesk-tseries ]]; then
    prompt="T-SERIES CONTROL // "
    lines=19
fi

choice=$(printf '%s\n' \
    '01 // STATUS      local node' \
    '02 // RUN         applications' \
    '03 // SYS         system monitor' \
    '04 // COMMS       network' \
    '05 // COMMS       WireGuard toggle' \
    '06 // I/O         audio' \
    '07 // I/O         bluetooth' \
    '08 // DISPLAY     monitor setup' \
    '09 // VISUAL      FIELD profile' \
    '10 // DESKTOP     wallpaper' \
    '11 // DESKTOP     theme' \
    '12 // TOOLS       clipboard' \
    '13 // TOOLS       screenshot' \
    '14 // TOOLS       keybinds' \
    '15 // SESSION     lock' \
    '16 // SESSION     power' \
    '17 // SYSTEM      restart UI' \
    '18 // SESSION     login theme' \
    '19 // TOOLS       Music' \
    '20 // TOOLS       Notes & Tasks' | \
    if [[ "$theme" == swirldesk-tseries || "$theme" == swirldesk-flightdeck ]]; then grep -v '^09 // VISUAL'; else cat; fi | \
    fuzzel --dmenu --prompt "$prompt" --width 48 --lines "$lines" --font 'JetBrainsMono Nerd Font:size=11')

case "$choice" in
    '19 // TOOLS       Music') exec "$HOME/.config/swirldesk/bin/swirl-music" ;;
    '20 // TOOLS       Notes & Tasks') exec "$HOME/.config/swirldesk/bin/swirl-notes" ;;
    '01 // STATUS      local node')
        if [[ "$theme" == swirldesk-tseries || "$theme" == swirldesk-flightdeck ]]; then "$HOME/.config/swirldesk/scripts/system-info.sh"; else "$HOME/.config/swirldesk/scripts/field-status-toggle.sh"; fi ;;
    '02 // RUN         applications') fuzzel ;;
    '03 // SYS         system monitor') kitty --class btop-floating -e btop ;;
    '04 // COMMS       network') nm-connection-editor ;;
    '05 // COMMS       WireGuard toggle') "$HOME/.config/swirldesk/scripts/wireguard-toggle.sh" ;;
    '06 // I/O         audio') pavucontrol ;;
    '07 // I/O         bluetooth')
        if command -v blueman-manager >/dev/null 2>&1; then blueman-manager; else notify-send 'FIELD // BT' 'blueman-manager not installed'; fi ;;
    '08 // DISPLAY     monitor setup')
        "$HOME/.config/swirldesk/bin/swirl-monitors" ;;
    '09 // VISUAL      FIELD profile')
        if [[ "$theme" != swirldesk-tseries && "$theme" != swirldesk-flightdeck ]]; then "$HOME/.config/swirldesk/scripts/field-wallpaper-profile.sh"; fi ;;
    '10 // DESKTOP     wallpaper') "$HOME/.config/swirldesk/scripts/wallpaper-select.sh" ;;
    '11 // DESKTOP     theme') "$HOME/.config/swirldesk/scripts/theme-switcher.sh" ;;
    '12 // TOOLS       clipboard') "$HOME/.config/swirldesk/scripts/clipboard.sh" ;;
    '13 // TOOLS       screenshot') "$HOME/.config/swirldesk/scripts/screenshot.sh" ;;
    '14 // TOOLS       keybinds') "$HOME/.config/swirldesk/scripts/keybinds-help.sh" ;;
    '15 // SESSION     lock') hyprlock ;;
    '16 // SESSION     power') "$HOME/.config/swirldesk/scripts/power-menu.sh" ;;
    '18 // SESSION     login theme') "$HOME/.config/swirldesk/scripts/greet-theme-menu.sh" ;;
    '17 // SYSTEM      restart UI') "$HOME/.config/swirldesk/scripts/restart-ui.sh" ;;
esac
