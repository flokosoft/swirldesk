#!/usr/bin/env bash
set -u
ROOT="$HOME/.config/swirldesk"
THEME="$(cat "$ROOT/state/current_theme_name" 2>/dev/null || true)"

# Theme-specific native panels; unsupported themes retain the Fuzzel fallback.
if [ "$THEME" = "swirldesk-field" ]; then
    exec "$ROOT/scripts/field-control-toggle.sh"
fi
if [ "$THEME" = "swirldesk-matrix" ]; then
    exec bash "$ROOT/themes/swirldesk-matrix/control/open.sh"
fi
if [ "$THEME" = "swirldesk-flightdeck" ]; then
    exec /usr/bin/python3 "$ROOT/scripts/flightdeck-control.py"
fi
if [ "$THEME" = "swirldesk-sandline" ] || [ "$THEME" = "swirldesk-tseries" ]; then
    exec "$ROOT/scripts/sandline-control-open.sh"
fi
exec "$ROOT/scripts/control-center-fallback.sh"
