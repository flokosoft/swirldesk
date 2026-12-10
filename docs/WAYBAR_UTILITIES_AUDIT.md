## 1.4.2 — SANDLINE Waybar layout (2026-12-10)

The maintainer accepted the 1.4.2-test.1 layout and requested publication. Exact SHA256-verified preview promoted with version and documentation changes only; manifest refreshed. Music and Notes stay together immediately after SANDLINE and before workspaces. SUPER + M/N, independent click actions, labels and geometry are unchanged. No new dependencies, assets, database or installer changes. The user acceptance covers the layout, not a new full independent graphical regression. Publication of 1.4.1 remains unconfirmed; provide separate cumulative patches from exact 1.4.0 and 1.4.1 sources. Use the patch matching the clean main checkout, validate before commit, and never force-push or overwrite a tag. Historical asset/license clearance remains open. See WAYBAR_UTILITIES_AUDIT.md and PUBLICATION.md. No remote verification or push performed here.

Final promotion checks: 42/42 targeted tests rerun (layout 5, Waybar 12, Music 13, Notes 12); isolated dry-run, upgrade and repeat from exact 1.4.0, 1.4.1 and 1.4.2-test.1 passed as nobody with SQLite byte preservation, private configuration, SSC and unchanged other themes and graphics. Upgrade test baseline allowlist extended; no runtime changes. Both cumulative patches checked against local synthetic Git repositories and source doctor. No independent live display test or remote verification.

## 1.4.2-test.1 — SANDLINE utility placement (2026-12-10)

The maintainer confirmed 1.4.1-test.2 worked and subsequently requested Music and Notes either before CPU or before workspaces. Chosen layout: SANDLINE, MUSIC, NOTES, workspaces, flexible center, right-side system group. The buttons retain their verified geometry, positive margins, actions, tooltips and SANDLINE-only SUPER + M/N shortcuts. Only the module order changes at runtime (CSS comment adjusted). No new dependencies, other theme, installer, monitor, SSC, Firefox, personal SQLite or artwork changes. Baseline: verified 1.4.1 source archive; publication of 1.4.1 itself is not confirmed, so use a separate test version rather than overwrite any published tag. No remote verification or push. Actual Waybar hitboxes and layout on dock/mobile monitors remain to be tested. Historical license/asset clearance remains open.

Executed: 42/42 targeted tests (layout/shortcuts 5, Waybar 12, Music 13, Notes 12); exact 1.4.1 and 1.4.1-test.2 dry-run, upgrade and repeat as nobody passed, including SQLite byte preservation, private configuration, SSC, all other themes and both desert assets. Source Doctor 752/752. No graphical Waybar run performed.


## 1.4.1 — SANDLINE maintenance release (2026-12-10)

The maintainer reported that TEST 2 now works and requested GitHub publication. Final promotion of the exact SHA256-verified TEST 2 source: version and documentation only, with regenerated manifest. Music and Notes stay adjacent after workspaces, equal-width labelled controls with independent click actions; CPU and other system modules remain on the right. SANDLINE-only SUPER + M (Music) and SUPER + N (Notes) with tooltip and help entries. Other themes, widgets, installer, personal notes database, SSC, Firefox, monitor profiles and dependencies remain unchanged. The maintainer's general live confirmation is not an independent per-output or per-shortcut check. TEST 2 recorded 42 successful targeted tests, native GTK3 CSS parsing and repeatable upgrades from 1.4.0 and TEST 1. See WAYBAR_UTILITIES_AUDIT.md for historical results and limitations. GitHub HEAD and licensing/asset clearance remain unverified; publish via SSH only after review. No new or changed artwork in 1.4.1. No push performed by the preparation environment.

Final promotion checks executed: 42/42 targeted tests rerun (layout/shortcuts 5, Notes 12, Music 13, Waybar 12). Exact 1.4.0 and TEST 2 archive upgrades and repeated upgrades passed as unprivileged user, including SSC, private environment/dock/Firefox files, byte-identical SQLite data, both desert assets and other theme files. Local cumulative patch applied to a synthetic Git commit of the complete verified 1.4.0 tree, including the historically tracked `matrix-support/settings/controller.old`; Source Doctor 752/752 and staged whitespace check passed. The remote repository was not accessed; local Git simulation is not remote verification. No functional runtime changes since TEST 2; only version, documentation, manifest and the upgrade test's accepted baselines changed.

# 1.4.1-test.2 — Adjacent utility buttons (2026-12-10)

- Verified exact TEST 1 archive against supplied SHA256. Both labelled utility modules are adjacent in modules-left after workspaces; Music then Notes. Equal CSS minimum width (64px), padding (9px horizontal), positive inner margins (2px per button), outer margins 8px/10px. System group on right begins with CPU. Center settings retained.
- SANDLINE-only SUPER + M and SUPER + N. Existing SUPER + SHIFT + M notification action remains unchanged. Tooltips and fallback help include both shortcuts. No other theme, shared keybind, installer, database or widget implementation changes.
- Executed: layout/shortcuts 5/5, Notes 12/12, Music 13/13, Waybar 12/12 (42 total). Native GTK3 CSS parser and Bash syntax passed. Fresh baseline installations without packages, dry-run, upgrades and repeated upgrades from both TEST 1 and FINAL passed as nobody; private notes SQLite bytes, SSC wrapper, personal environment, dock profile, artwork and other theme files retained.
- Pending: actual Waybar allocations, especially narrow displays, local shortcut collisions and live theme switching. Not a complete regression or full APT install. No remote HEAD verification or push. Original license/asset review remains applicable.

---

# 1.4.1-test.1 — Waybar utilities audit (2026-12-10)

Baseline: exact SHA256-verified 1.4.0 archive from the publication kit. The maintainer confirmed the published version and reported Notes was difficult/impossible to click between Music and CPU. The observed live behavior was not reproduced in this environment. No claim is made that GTK event boxes were actually overlapping.

## Changes
- SANDLINE Waybar: Notes after workspaces on the left; Music remains right. Text labels NOTES / ♫ MUSIC, padded buttons with visible hover contrast and positive margins, CPU inset. Flexible center (`fixed-center: false`) and 22-character title limit.
- SANDLINE-only SUPER + N in managed appearance.conf, not shared keybinds. Tooltip and fallback help show the shortcut. No packaged binding collision; local external binds require a live check. Existing SUPER + SHIFT + N is unchanged.
- Version and documentation; no package, database, Firefox, SSC, other theme or monitor changes.

## Executed
- Utility layout and shortcut contracts: 5/5.
- Notes store and launcher: 12/12.
- Music: 13/13.
- Waybar/monitor restart: 12/12.
- Native GTK3 CSS parsing under Xvfb: passed; not a Waybar rendering or click test.
- Bash syntax for help: passed.
- Exact baseline fresh install without packages, dry-run, upgrade and repeat as unprivileged user: passed, including SQLite data, SSC wrapper keybind, private environment, local dock profile, artwork and all other theme files.

## Pending
- Actual Waybar rendering and clickable regions on mobile and docked outputs, including many workspaces/tray items.
- Local shortcut collision check, opening Notes via SUPER + N, and theme switching.
- Remote HEAD reconciliation before pushing; no remote push/tag performed. Original publication asset/license review remains applicable. No full fresh APT installation or complete regression claimed for this maintenance preview.
