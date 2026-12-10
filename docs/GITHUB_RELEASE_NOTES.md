# SwirlDesk 1.4.2 — SANDLINE Waybar Layout Update

## Changes

- Music and Notes are now adjacent, equally styled buttons **before the workspace indicators**, directly after SANDLINE.
- Both retain independent click targets, improved labels and tooltips, separated from CPU and system indicators.
- `SUPER + M` opens Music; `SUPER + N` opens Notes & Tasks when SANDLINE is active.
- Includes the 1.4.1 usability improvements for users upgrading directly from 1.4.0.

No new dependencies, database changes, installer changes or new artwork. Other themes and Firefox/SSC integration remain unchanged.

## Upgrade

From a separate clean checkout or extracted archive, as the normal desktop user: close Notes & Tasks, back up personal data, run `./bin/swirldesk-doctor --source`, then `./install.sh --upgrade --no-packages --dry-run`. If there are no conflicts and dependencies are already installed, run `./install.sh --upgrade --no-packages`. Reselect SANDLINE.

## Validation

The maintainer accepted the 1.4.2-test.1 layout. Final promotion changes version and documentation only. See `docs/WAYBAR_UTILITIES_AUDIT.md` for checks and limitations.
