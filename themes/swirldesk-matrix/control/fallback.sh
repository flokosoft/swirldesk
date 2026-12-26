#!/usr/bin/env bash
set -u
ROOT="$HOME/.config/swirldesk"
choice=$(printf '%s\n' 'music' 'notes & tasks' 'system monitor' 'search applications' 'network settings' 'toggle VPN' 'audio mixer' 'switch theme' 'login theme' 'visual profile' 'digital session' 'lock session' 'session menu' | fuzzel --dmenu --prompt 'console > ' --width 42 --lines 13) || exit 0
case "$choice" in
 'music') exec "$ROOT/bin/swirl-music" ;;
 'notes & tasks') exec "$ROOT/bin/swirl-notes" ;;
 'system monitor') exec kitty --class btop-floating -e btop ;;
 'search applications') exec "$ROOT/scripts/launcher.sh" ;;
 'network settings') exec nm-connection-editor ;;
 'toggle VPN') exec "$ROOT/scripts/wireguard-toggle.sh" ;;
 'audio mixer') exec pavucontrol ;;
 'login theme') exec "$ROOT/scripts/greet-theme-menu.sh" ;;
 'switch theme') exec "$ROOT/scripts/theme-switcher.sh" ;;
 'visual profile') exec "$ROOT/themes/swirldesk-matrix/visual/profile.sh" ;;
 'digital session') exec "$ROOT/themes/swirldesk-matrix/session/digital/ctl.sh" menu ;;
 'lock session') exec hyprlock ;;
 'session menu') exec "$ROOT/scripts/power-menu.sh" ;;
esac
