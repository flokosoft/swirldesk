#!/usr/bin/env bash

ROOT="$HOME/.config/swirldesk"
CACHE_FILE="$ROOT/state/current_wallpaper"
WALLPAPER_DIR="$HOME/Bilder/Wallpapers"

if ! command -v swaybg >/dev/null 2>&1; then
    exit 1
fi

WALLPAPER=""
if [ -f "$CACHE_FILE" ]; then
    WALLPAPER=$(cat "$CACHE_FILE")
fi

# A saved valid wallpaper remains authoritative (including custom choices).
# For a fresh install or a missing image, prefer the active theme's default.
if [ ! -f "$WALLPAPER" ]; then
    theme="$(cat "$ROOT/state/current_theme_name" 2>/dev/null || true)"
    case "$theme" in
        swirldesk-debian|swirldesk-graphite|swirldesk-sandline|swirldesk-tseries|swirldesk-flightdeck)
            if [ -f "$ROOT/themes/$theme/theme.conf" ]; then
                unset THEME_WALLPAPER
                . "$ROOT/themes/$theme/theme.conf"
                if [ -n "${THEME_WALLPAPER:-}" ]; then
                    WALLPAPER="$ROOT/$THEME_WALLPAPER"
                fi
            fi
            ;;
    esac
    if [ ! -f "$WALLPAPER" ]; then
        WALLPAPER=$(find "$WALLPAPER_DIR" -type f \
            \( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" \) \
            2>/dev/null | shuf -n 1)
    fi
fi

if [ -n "$WALLPAPER" ] && [ -f "$WALLPAPER" ]; then
    pkill swaybg 2>/dev/null || true
    swaybg -i "$WALLPAPER" -m fill &
fi
