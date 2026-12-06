#!/usr/bin/env bash
# Stop portal frontend/backend while the compositor still exists.
set -u
[[ ${XDG_CURRENT_DESKTOP:-} == Hyprland && -n ${HYPRLAND_INSTANCE_SIGNATURE:-} && -n ${WAYLAND_DISPLAY:-} ]] || exit 1
STATE="${XDG_STATE_HOME:-$HOME/.local/state}/swirldesk"
mkdir -p "$STATE" || exit 1
log() { printf '[%s] logout: %s\n' "$(date -Is)" "$*" >>"$STATE/startup.log"; }
log "Sitzungsende: $HYPRLAND_INSTANCE_SIGNATURE"
if ! timeout -k 1s 5s systemctl --user stop xdg-desktop-portal.service >>"$STATE/startup.log" 2>&1 ||
   ! timeout -k 1s 5s systemctl --user stop xdg-desktop-portal-gtk.service xdg-desktop-portal-hyprland.service >>"$STATE/startup.log" 2>&1; then
    log 'Portal stop fehlgeschlagen; Abmeldung abgebrochen'
    notify-send -u critical 'SwirlDesk // Logout' 'Portal konnte nicht beendet werden. Erneut versuchen.' 2>/dev/null || true
    exit 1
fi
log 'Portale beendet; Hyprland exit'
exec hyprctl dispatch exit
