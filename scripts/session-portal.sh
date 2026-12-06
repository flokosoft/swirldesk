#!/usr/bin/env bash
# Called once per new Hyprland session, not on theme change or hotplug.
set -u
[[ ${XDG_CURRENT_DESKTOP:-} == Hyprland && -n ${HYPRLAND_INSTANCE_SIGNATURE:-} && -n ${WAYLAND_DISPLAY:-} ]] || exit 1
export XDG_SESSION_TYPE=wayland
log() { printf '[%s] portal: %s\n' "$(date -Is)" "$*"; }
log "Sitzungsinitialisierung: ${HYPRLAND_INSTANCE_SIGNATURE}"
vars=(WAYLAND_DISPLAY XDG_CURRENT_DESKTOP XDG_SESSION_TYPE HYPRLAND_INSTANCE_SIGNATURE)
[[ -z ${DISPLAY:-} ]] || vars+=(DISPLAY)
if ! timeout -k 1s 4s dbus-update-activation-environment --systemd "${vars[@]}"; then
    log 'Umgebung konnte nicht synchronisiert werden'; exit 1
fi
# Retire stale frontend/backend connections before the first Waybar request.
# Limit waits; a portal failure must never prevent access to the desktop.
if ! timeout -k 1s 4s systemctl --user stop xdg-desktop-portal.service; then log 'Frontend stop fehlgeschlagen'; fi
if ! timeout -k 1s 4s systemctl --user stop xdg-desktop-portal-gtk.service xdg-desktop-portal-hyprland.service; then log 'Backend stop fehlgeschlagen'; fi
# Only loaded units match; an unloaded unit does not need its counter reset.
if ! timeout -k 1s 3s systemctl --user reset-failed 'xdg-desktop-portal*.service'; then log 'Startlimit reset fehlgeschlagen'; fi
if ! timeout -k 1s 5s systemctl --user start xdg-desktop-portal-gtk.service xdg-desktop-portal-hyprland.service; then log 'Backend start fehlgeschlagen'; fi
if ! timeout -k 1s 5s systemctl --user start xdg-desktop-portal.service; then log 'Frontend start fehlgeschlagen'; fi
if timeout -k 1s 3s busctl --user --timeout=2s call org.freedesktop.portal.Desktop /org/freedesktop/portal/desktop org.freedesktop.portal.Settings Read ss org.freedesktop.appearance color-scheme; then
    log 'Settings bereit'; exit 0
fi
log 'Settings noch nicht bereit; Desktopstart wird fortgesetzt'; exit 1
