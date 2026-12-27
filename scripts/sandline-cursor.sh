#!/usr/bin/env bash
# Register local theme without replacing private directories or links.
set -u
ROOT="$HOME/.config/swirldesk"
choose_cursor() {
    case "$1" in
        swirldesk-sandline) name=SwirlDesk-Sandline-Cursors ;;
        swirldesk-tseries) name=SwirlDesk-TSeries-Cursors ;;
        swirldesk-flightdeck) name=SwirlDesk-Flightdeck-Cursors ;;
        *) return 1 ;;
    esac
    src="$ROOT/themes/$1/cursors/$name"
    dests=("$HOME/.local/share/icons/$name" "$HOME/.icons/$name")
}
# libXcursor may search ~/.icons but not ~/.local/share/icons.
# Accept the exact manual workaround (including an equivalent chained link).
register() {
    [[ -f "$src/index.theme" && -r "$src/cursors/left_ptr" ]] || return 1
    local dest expected
    expected=$(readlink -f -- "$src") || return 1
    # Check both destinations before creating either one.
    for dest in "${dests[@]}"; do
        if [[ -e "$dest" || -L "$dest" ]]; then
            [[ -L "$dest" && $(readlink -f -- "$dest") == "$expected" ]] || return 1
        fi
    done
    for dest in "${dests[@]}"; do
        if [[ ! -e "$dest" && ! -L "$dest" ]]; then
            mkdir -p -- "${dest%/*}" && ln -sT -- "$src" "$dest" || return 1
        fi
    done
}
case "${1:-apply}" in
    register) choose_cursor "${2:-swirldesk-sandline}" && register ;;
    apply)
        theme=$(cat "$ROOT/state/current_theme_name" 2>/dev/null || true)
        case "$theme" in swirldesk-sandline|swirldesk-field|swirldesk-matrix|swirldesk-debian|swirldesk-graphite|swirldesk-tseries|swirldesk-flightdeck) ;; *) exit 1 ;; esac
        conf="$ROOT/themes/$theme/hypr/cursor.conf"
        cursor=$(sed -n 's/^env = XCURSOR_THEME,//p' "$conf" | head -n1)
        size=$(sed -n 's/^env = XCURSOR_SIZE,//p' "$conf" | head -n1)
        [[ "$cursor" =~ ^[A-Za-z0-9._-]+$ && "$size" =~ ^[0-9]+$ ]] || exit 1
        if [[ "$theme" == swirldesk-sandline || "$theme" == swirldesk-tseries || "$theme" == swirldesk-flightdeck ]]; then choose_cursor "$theme" && register || exit 1; fi
        if command -v gsettings >/dev/null; then
            gsettings set org.gnome.desktop.interface cursor-theme "$cursor" || true
            gsettings set org.gnome.desktop.interface cursor-size "$size" || true
        fi
        hyprctl setcursor "$cursor" "$size"
        ;;
    *) exit 2 ;;
esac
