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
    # Reapply SANDLINE or T-SERIES cursor on a new session, without changing local env files.
    if [[ $(cat "$ROOT/state/current_theme_name" 2>/dev/null || true) =~ ^swirldesk-(sandline|tseries|flightdeck)$ ]]; then
        if ! "$ROOT/scripts/sandline-cursor.sh" apply >>"$STATE/startup.log" 2>&1; then
            printf '[%s] Theme cursor activation failed (check links)\n' "$(date -Is)" >>"$STATE/startup.log"
        fi
    fi
    if ! "$ROOT/scripts/gtk-theme-sync.sh" >>"$STATE/startup.log" 2>&1; then
        printf '[%s] GTK appearance synchronization failed\n' "$(date -Is)" >>"$STATE/startup.log"
    fi
    if [[ -x "$ROOT/bin/swirl-firefox" ]] && ! "$ROOT/bin/swirl-firefox" sync >>"$STATE/startup.log" 2>&1; then
        printf '[%s] Firefox CSS synchronization failed (private CSS retained)\n' "$(date -Is)" >>"$STATE/startup.log"
    fi
    # Keep one portal initialization ahead of both potential Waybar starters.
    # A timeout is logged, not fatal to the login.
    "$ROOT/scripts/session-portal.sh" >>"$STATE/startup.log" 2>&1 || true
    printf '[%s] Monitor Manager und Waybar starten\n' "$(date -Is)" >>"$STATE/startup.log"
    python3 "$ROOT/scripts/monitor-manager.py" watch &
    MODE=ensure
fi
python3 "$ROOT/scripts/waybar-restart.py" "$MODE"
