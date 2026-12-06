#!/usr/bin/env bash
# Lid policy only. Never change monitor rules, never disable eDP-1.
set -euo pipefail
case "${1:-}" in
  open|sync) exit 0 ;;
  close)
    sleep 1
    monitors=$(hyprctl -j monitors) || exit 1
    # Fail closed: only suspend when a single internal display is confirmed.
    if jq -e 'type == "array" and length == 1 and (.[0].name | startswith("eDP-"))' <<<"$monitors" >/dev/null; then
      loginctl lock-session
      systemctl suspend
    fi
    ;;
  *) echo "Usage: $0 {open|close|sync}" >&2; exit 2 ;;
esac
