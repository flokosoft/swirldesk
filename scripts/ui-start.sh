#!/usr/bin/env bash
set -u
ROOT="$HOME/.config/swirldesk"
MODE=${1:-ensure}
# Visible background and notification setup are independent of portal readiness.
"$ROOT/scripts/dunst-start.sh" >/dev/null 2>&1 &
(
    "$ROOT/scripts/wallpaper-restore.sh" >/dev/null 2>&1
    if [[ $(cat "$ROOT/state/current_theme_name" 2>/dev/null || true) == swirldesk-matrix ]]; then
        "$ROOT/themes/swirldesk-matrix/visual/profile.sh" --status >/dev/null 2>&1 || true
    fi
) &
if [[ $MODE == login ]]; then
    STATE="${XDG_STATE_HOME:-$HOME/.local/state}/swirldesk"
    mkdir -p "$STATE"
    # Keep one portal initialization ahead of both potential Waybar starters.
    # A timeout is logged, not fatal to the login.
    "$ROOT/scripts/session-portal.sh" >>"$STATE/startup.log" 2>&1 || true
    printf '[%s] Monitor Manager und Waybar starten\n' "$(date -Is)" >>"$STATE/startup.log"
    python3 "$ROOT/scripts/monitor-manager.py" watch &
    MODE=ensure
fi
python3 "$ROOT/scripts/waybar-restart.py" "$MODE"
