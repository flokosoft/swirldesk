#!/usr/bin/env bash

THEMES_DIR="$HOME/.config/swirldesk/themes"
STATE_DIR="$HOME/.config/swirldesk/state"
CURRENT_THEME_LINK="$STATE_DIR/current_theme"

mkdir -p "$STATE_DIR"

# Legacy component directories (dunst, kitty, waybar, ...) are not themes.
# Only list complete candidates; retain support for compatible local themes.
mapfile -t themes < <(
    while IFS= read -r candidate; do
        valid=1
        for req in hypr/colors.conf hypr/appearance.conf hypr/cursor.conf hypr/gtk.conf firefox/userChrome.css; do
            [[ -f "$THEMES_DIR/$candidate/$req" ]] || { valid=0; break; }
        done
        [[ "$valid" == 1 ]] && printf '%s\n' "$candidate"
    done < <(find "$THEMES_DIR" -mindepth 1 -maxdepth 1 -type d -printf "%f\n" | sort)
)

if [ "${#themes[@]}" -eq 0 ]; then
    notify-send "SwirlDesk Theme" "Keine Themes gefunden"
    exit 1
fi

choice=$(printf "%s\n" "${themes[@]}" | fuzzel \
    --dmenu \
    --prompt "SwirlDesk Theme: " \
    --width 42 \
    --lines 12 \
    --font "JetBrainsMono Nerd Font:size=11")

[ -z "$choice" ] && exit 0
if ! printf '%s\n' "${themes[@]}" | grep -Fxq -- "$choice"; then
    notify-send "SwirlDesk Theme" "Theme nicht in der Auswahlliste" || true
    exit 1
fi

selected="$THEMES_DIR/$choice"
previous_theme="$(cat "$STATE_DIR/current_theme_name" 2>/dev/null || true)"

if [ ! -d "$selected" ]; then
    notify-send "SwirlDesk Theme" "Theme nicht gefunden: $choice"
    exit 1
fi

# Validate the Hyprland-facing core before changing the active theme. A partial
# extraction must never leave Hyprland sourcing files that are not present.
for req in hypr/colors.conf hypr/appearance.conf hypr/cursor.conf hypr/gtk.conf firefox/userChrome.css; do
    if [ ! -f "$selected/$req" ]; then
        notify-send "SwirlDesk Theme" "Theme incomplete: $choice/$req"
        exit 1
    fi
done

# FLIGHTDECK pilot: do not replace personal desktop configs on selection.
if [[ "$choice" == swirldesk-flightdeck || "$previous_theme" == swirldesk-flightdeck ]]; then
    root="$HOME/.config/swirldesk"
    for rel in waybar/config waybar/style.css fuzzel/fuzzel.ini dunst/dunstrc kitty/kitty.conf hypr/hyprlock.conf gtk-3.0/settings.ini gtk-3.0/gtk.css gtk-4.0/settings.ini gtk-4.0/gtk.css; do
        dest="$HOME/.config/$rel"
        if [[ -e "$dest" || -L "$dest" ]]; then
            resolved=$(readlink -f -- "$dest" 2>/dev/null || true)
            if [[ ! -L "$dest" || ( "$resolved" != "$root/themes/"* && "$resolved" != "$root/hypr/hyprlock.conf" ) ]]; then
                notify-send 'SwirlDesk FLIGHTDECK' "Private Konfiguration bleibt geschützt: $rel" || true
                exit 1
            fi
        fi
    done
fi

# Register custom cursor before selecting it. Do not overwrite private icons.
if [[ "$choice" == swirldesk-sandline || "$choice" == swirldesk-tseries || "$choice" == swirldesk-flightdeck ]]; then
    if ! "$HOME/.config/swirldesk/scripts/sandline-cursor.sh" register "$choice"; then
        notify-send 'SwirlDesk' 'Theme-Cursor fehlt oder ist lokal angepasst' || true
        exit 1
    fi
fi

# Atomic-ish replacement of the current_theme symlink (GNU mv -T on Debian).
tmp_link="$STATE_DIR/.current_theme.$$"
rm -f "$tmp_link"
ln -s "$selected" "$tmp_link"
mv -Tf "$tmp_link" "$CURRENT_THEME_LINK"
echo "$choice" > "$STATE_DIR/current_theme_name"

# Optional login theme: never request privileges or block desktop switching.
if [ -f "$HOME/.config/swirldesk/scripts/greet-theme.py" ] && [ "$choice" != swirldesk-flightdeck ]; then
    python3 "$HOME/.config/swirldesk/scripts/greet-theme.py" sync >/dev/null 2>&1 || true
fi

# Only switch a managed Fastfetch config; never overwrite a private file/link.
fetch_link="$HOME/.config/fastfetch/config.jsonc"
fetch_default="$HOME/.config/swirldesk/fastfetch/config.jsonc"
fetch_sandline="$THEMES_DIR/swirldesk-sandline/fastfetch/config.jsonc"
fetch_tseries="$THEMES_DIR/swirldesk-tseries/fastfetch/config.jsonc"
fetch_flightdeck="$THEMES_DIR/swirldesk-flightdeck/fastfetch/config.jsonc"
fetch_target="$fetch_default"
case "$choice" in
    swirldesk-sandline) fetch_target="$fetch_sandline" ;;
    swirldesk-tseries) fetch_target="$fetch_tseries" ;;
    swirldesk-flightdeck) fetch_target="$fetch_flightdeck" ;;
esac
if [ -L "$fetch_link" ]; then
    fetch_current="$(readlink -f "$fetch_link")"
    if [[ "$fetch_current" == "$fetch_default" || "$fetch_current" == "$fetch_sandline" || "$fetch_current" == "$fetch_tseries" || "$fetch_current" == "$fetch_flightdeck" || $(readlink -- "$fetch_link") == "$CURRENT_THEME_LINK/fastfetch/config.jsonc" ]]; then
        ln -sfn "$fetch_target" "$fetch_link"
    fi
elif [ ! -e "$fetch_link" ]; then
    mkdir -p "$(dirname "$fetch_link")"
    ln -s "$fetch_target" "$fetch_link"
fi

# Waybar
if [ -f "$selected/waybar/config" ] && [ -f "$selected/waybar/style.css" ]; then
    ln -sf "$selected/waybar/config" "$HOME/.config/waybar/config"
    ln -sf "$selected/waybar/style.css" "$HOME/.config/waybar/style.css"
fi

# Fuzzel
if [ -f "$selected/fuzzel/fuzzel.ini" ]; then
    mkdir -p "$HOME/.config/fuzzel"
    ln -sf "$selected/fuzzel/fuzzel.ini" "$HOME/.config/fuzzel/fuzzel.ini"
fi

# Dunst
if [ -f "$selected/dunst/dunstrc" ]; then
    mkdir -p "$HOME/.config/dunst"
    ln -sf "$selected/dunst/dunstrc" "$HOME/.config/dunst/dunstrc"
fi

# Hyprlock
# FIELD ships a theme-specific lockscreen. Other themes fall back to the
# original SwirlDesk lockscreen, so switching themes remains reversible.
mkdir -p "$HOME/.config/hypr"
if [ -f "$selected/hyprlock/hyprlock.conf" ]; then
    ln -sfn "$selected/hyprlock/hyprlock.conf" "$HOME/.config/hypr/hyprlock.conf"
else
    ln -sfn "$HOME/.config/swirldesk/hypr/hyprlock.conf" "$HOME/.config/hypr/hyprlock.conf"
fi

# Kitty
if [ -f "$selected/kitty/kitty.conf" ]; then
    mkdir -p "$HOME/.config/kitty"
    ln -sf "$selected/kitty/kitty.conf" "$HOME/.config/kitty/kitty.conf"
fi

# Register selected overlay without deleting other themes or private icons.
icon_theme="$(sed -n 's/^gtk-icon-theme-name=//p' "$selected/gtk/settings.ini" | head -n1)"
icon_ready=1
if [[ "$icon_theme" =~ ^SwirlDesk-(FIELD|MATRIX|DEBIAN|GRAPHITE|SANDLINE|T-SERIES|FLIGHTDECK)$ ]]; then
    icon_source="$selected/icons/$icon_theme"
    icon_link="$HOME/.local/share/icons/$icon_theme"
    if [ ! -f "$icon_source/index.theme" ]; then
        icon_ready=0
    elif [ -e "$icon_link" ] || [ -L "$icon_link" ]; then
        if [ "$(readlink -f "$icon_link")" != "$icon_source" ]; then icon_ready=0; fi
    else
        mkdir -p "$HOME/.local/share/icons" && ln -s "$icon_source" "$icon_link" || icon_ready=0
    fi
    if [ "$icon_ready" = 0 ]; then
        notify-send 'SwirlDesk Icons' "Icon-Theme fehlt oder ist lokal angepasst: $icon_theme" || true
    fi
fi

# GTK
if [ -f "$selected/gtk/settings.ini" ]; then
    mkdir -p "$HOME/.config/gtk-3.0"
    mkdir -p "$HOME/.config/gtk-4.0"
    ln -sf "$selected/gtk/settings.ini" "$HOME/.config/gtk-3.0/settings.ini"
    ln -sf "$selected/gtk/settings.ini" "$HOME/.config/gtk-4.0/settings.ini"
fi
if [ -f "$selected/gtk/gtk-3.css" ]; then
    ln -sf "$selected/gtk/gtk-3.css" "$HOME/.config/gtk-3.0/gtk.css"
elif [ -L "$HOME/.config/gtk-3.0/gtk.css" ] && readlink -f "$HOME/.config/gtk-3.0/gtk.css" | grep -q '/swirldesk/themes/'; then
    rm -f "$HOME/.config/gtk-3.0/gtk.css"
fi
if [ -f "$selected/gtk/gtk-4.css" ]; then
    ln -sf "$selected/gtk/gtk-4.css" "$HOME/.config/gtk-4.0/gtk.css"
elif [ -L "$HOME/.config/gtk-4.0/gtk.css" ] && readlink -f "$HOME/.config/gtk-4.0/gtk.css" | grep -q '/swirldesk/themes/'; then
    rm -f "$HOME/.config/gtk-4.0/gtk.css"
fi

# Synchronize the desktop icon preference for every theme, including reselection.
if [ "$icon_ready" = 1 ] && [ -n "$icon_theme" ] && command -v gsettings >/dev/null 2>&1; then
    if ! gsettings set org.gnome.desktop.interface icon-theme "$icon_theme" 2>/dev/null; then
        notify-send 'SwirlDesk Icons' 'GSettings konnte nicht synchronisiert werden' || true
    fi
fi

# Sync GTK theme and dark appearance for browser/toolkit consumers.
if [ -x "$HOME/.config/swirldesk/scripts/gtk-theme-sync.sh" ]; then
    "$HOME/.config/swirldesk/scripts/gtk-theme-sync.sh" >/dev/null 2>&1 || notify-send 'SwirlDesk GTK' 'GTK-Einstellungen konnten nicht synchronisiert werden' || true
fi

# Only explicitly registered, hash-verified Firefox profile copies are updated.
if [ -x "$HOME/.config/swirldesk/bin/swirl-firefox" ]; then
    "$HOME/.config/swirldesk/bin/swirl-firefox" sync >/dev/null 2>&1 || notify-send 'SwirlDesk Firefox' 'CSS nicht synchronisiert; swirl-firefox sync prüfen' || true
fi

# Only change an absent or precisely recognized project-owned Starship link.
starship_link="$HOME/.config/starship.toml"
starship_managed=0
if [ -L "$starship_link" ]; then
    starship_target=$(readlink -f -- "$starship_link")
    if [[ $(readlink -- "$starship_link") == "$CURRENT_THEME_LINK/starship/starship.toml" ]]; then starship_managed=1; fi
    for t in field matrix sandline debian graphite tseries flightdeck; do
        if [[ "$starship_target" == "$THEMES_DIR/swirldesk-$t/starship/starship.toml" ]]; then starship_managed=1; fi
    done
fi
if [ -f "$selected/starship/starship.toml" ]; then
    if [[ "$starship_managed" == 1 ]]; then
        ln -sfnT -- "$selected/starship/starship.toml" "$starship_link"
    elif [[ ! -e "$starship_link" && ! -L "$starship_link" ]]; then
        ln -s -- "$selected/starship/starship.toml" "$starship_link"
    else
        notify-send 'SwirlDesk' 'Private Starship-Konfiguration bleibt erhalten' || true
    fi
elif [[ "$starship_managed" == 1 ]]; then
    rm -f -- "$starship_link"
fi

# FLIGHTDECK: remember the prior wallpaper without touching other profile state.
if [[ "$choice" == swirldesk-flightdeck && "$previous_theme" != swirldesk-flightdeck ]]; then
    if [[ -r "$STATE_DIR/current_wallpaper" ]]; then
        prev_wall=$(cat "$STATE_DIR/current_wallpaper")
        if [[ -f "$prev_wall" ]]; then
            fd_tmp=$(mktemp "$STATE_DIR/.flightdeck-wall.XXXXXX") || exit 1
            printf '%s\n%s\n' "$previous_theme" "$prev_wall" > "$fd_tmp"
            mv -Tf -- "$fd_tmp" "$STATE_DIR/flightdeck_previous_wallpaper"
        fi
    fi
fi

# MATRIX wallpaper transition: keep the pre-MATRIX wallpaper for themes without a default.
if [ "$choice" = "swirldesk-matrix" ] && [ "$previous_theme" != "swirldesk-matrix" ]; then
    if [ -s "$STATE_DIR/current_wallpaper" ]; then
        cp "$STATE_DIR/current_wallpaper" "$STATE_DIR/matrix_previous_wallpaper"
    else
        rm -f "$STATE_DIR/matrix_previous_wallpaper"
    fi
fi

# Theme wallpaper (optional)
# A theme may set THEME_WALLPAPER relative to ~/.config/swirldesk in theme.conf.
if [ -f "$selected/theme.conf" ]; then
    unset THEME_WALLPAPER THEME_WALLPAPER_MODE
    # shellcheck disable=SC1090
    . "$selected/theme.conf"

    if [ -n "${THEME_WALLPAPER:-}" ]; then
        wallpaper="$HOME/.config/swirldesk/$THEME_WALLPAPER"
        wallpaper_mode="${THEME_WALLPAPER_MODE:-fill}"

        if [ "$choice" = "swirldesk-matrix" ] && [ -x "$selected/visual/profile.sh" ]; then
            # Restore the saved MATRIX profile rather than its default image.
            if ! "$selected/visual/profile.sh" --quiet --restore; then
                notify-send "MATRIX // VISUAL" "Profile restore failed; select VIS in Waybar" || true
            fi
        elif [ -f "$wallpaper" ] && command -v swaybg >/dev/null 2>&1; then
            pkill swaybg 2>/dev/null || true
            swaybg -i "$wallpaper" -m "$wallpaper_mode" &
            echo "$wallpaper" > "$STATE_DIR/current_wallpaper"
        fi
    fi
fi

# When leaving MATRIX for a theme without its own wallpaper, restore the previous image.
if [ "$previous_theme" = "swirldesk-matrix" ] && [ "$choice" != "swirldesk-matrix" ]; then
    if [ -z "${THEME_WALLPAPER:-}" ] && [ -r "$STATE_DIR/matrix_previous_wallpaper" ]; then
        old_wallpaper="$(cat "$STATE_DIR/matrix_previous_wallpaper")"
        if [ -f "$old_wallpaper" ] && command -v swaybg >/dev/null 2>&1; then
            pkill swaybg 2>/dev/null || true
            swaybg -i "$old_wallpaper" -m fill &
            printf '%s\n' "$old_wallpaper" > "$STATE_DIR/current_wallpaper"
        fi
    fi
fi

# FIELD visual profile persistence. Theme switching normally applies the
# theme.conf wallpaper first; FIELD then restores the user's selected visual
# profile (clean / AOR1 ghost / MultiCam ghost) without adding another keybind.
if [ "$choice" = "swirldesk-field" ] && [ -x "$HOME/.config/swirldesk/scripts/field-wallpaper-profile.sh" ]; then
    profile="$(cat "$STATE_DIR/field_wallpaper_profile" 2>/dev/null || echo clean)"
    "$HOME/.config/swirldesk/scripts/field-wallpaper-profile.sh" --quiet --apply "$profile" 2>/dev/null || true
fi

# Restore the exact previous choice when returning straight from FLIGHTDECK.
if [[ "$previous_theme" == swirldesk-flightdeck && "$choice" != swirldesk-flightdeck && -f "$STATE_DIR/flightdeck_previous_wallpaper" ]]; then
    mapfile -t fd_prev < "$STATE_DIR/flightdeck_previous_wallpaper"
    if [[ "${fd_prev[0]:-}" == "$choice" && -f "${fd_prev[1]:-}" ]] && command -v swaybg >/dev/null 2>&1; then
        pkill swaybg 2>/dev/null || true
        swaybg -i "${fd_prev[1]}" -m fill &
        printf '%s\n' "${fd_prev[1]}" > "$STATE_DIR/current_wallpaper"
    fi
fi

# Cursor
if [ -f "$selected/hypr/cursor.conf" ]; then
    if grep -q "XCURSOR_THEME" "$selected/hypr/cursor.conf"; then
        CURSOR_THEME="$(grep "XCURSOR_THEME" "$selected/hypr/cursor.conf" | head -n1 | cut -d',' -f2)"
        CURSOR_SIZE="$(grep "XCURSOR_SIZE" "$selected/hypr/cursor.conf" | head -n1 | cut -d',' -f2)"

        CURSOR_SIZE="${CURSOR_SIZE:-24}"

        mkdir -p "$HOME/.icons/default"
        cat > "$HOME/.icons/default/index.theme" <<EOF
[Icon Theme]
Inherits=$CURSOR_THEME
EOF

        mkdir -p "$HOME/.local/share/icons/default"
        ln -sf "$HOME/.icons/default/index.theme" "$HOME/.local/share/icons/default/index.theme"

        gsettings set org.gnome.desktop.interface cursor-theme "$CURSOR_THEME" 2>/dev/null || true
        gsettings set org.gnome.desktop.interface cursor-size "$CURSOR_SIZE" 2>/dev/null || true
    fi
fi

hyprctl reload 2>/dev/null
# Explicit runtime application after reload, including restoring the next theme.
if [[ "$choice" == swirldesk-sandline || "$previous_theme" == swirldesk-sandline || "$choice" == swirldesk-tseries || "$previous_theme" == swirldesk-tseries || "$choice" == swirldesk-flightdeck || "$previous_theme" == swirldesk-flightdeck ]]; then
    if [[ -x "$HOME/.config/swirldesk/scripts/sandline-cursor.sh" ]]; then
        "$HOME/.config/swirldesk/scripts/sandline-cursor.sh" apply >/dev/null 2>&1 || notify-send 'SwirlDesk' 'Cursor-Anwendung nicht bestätigt' || true
    fi
fi

pkill -x dunst 2>/dev/null || true
"$HOME/.config/swirldesk/scripts/dunst-start.sh" >/dev/null 2>&1 || true
python3 "$HOME/.config/swirldesk/scripts/waybar-restart.py" restart || notify-send "SwirlDesk" "Waybar-Neustart fehlgeschlagen"

# dunst-start.sh already verifies ownership of org.freedesktop.Notifications.
# Avoid dunstctl here because its private control interface can race with D-Bus
# activation on some Debian/Wayland sessions.
if command -v gdbus >/dev/null 2>&1; then
    ntf_owner=$(gdbus call --session --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.Notifications 2>/dev/null || true)
    [[ "$ntf_owner" == *true* ]] && notify-send "FIELD // THEME" "$choice active"
fi
