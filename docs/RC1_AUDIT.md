# SwirlDesk 1.4.0-rc.1 — release candidate audit

Date: 2026-12-09. Base: exact `swirldesk-1.4.0-test.9-HF2.tar.gz`, SHA256 `a8da77b8910f74ddbba0a9552d7679173cdbeea8c6bc4a6bdc0c5a86e4801176`. User confirmed the Notes checkbox correction (“perfekt. nun passt alles”), TEST 7 10/10 and TEST 8 13/13, and Firefox/Desert artwork positive live feedback. This is user-reported validation, not a fully observed all-theme acceptance. Feature freeze: only defects, consistency, installer and docs.

## Changes

- SANDLINE GTK3/GTK4: explicit accent, check/radio checked/disabled/hover, switch, scale/progress, focus and selected text/row colors. GTK3 Notes-specific CSS remains intact; music cover checkbox gains scoped explicit styling. Other four theme asset trees unchanged. GTK4 selectors are static-reviewed only; GTK4 library unavailable here.
- Theme selector filters legacy component directories and incomplete themes; rejects choices not actually in the displayed list. Compatible complete local themes are not deliberately removed; only the five built-in palettes have full supported integration.
- Installer orders file additions/updates before the main Hyprland include, followed by retired-file removals and manifest update. Reduces risk of transient missing includes on upgrade; does not promise atomic live compositor reloads. No change to existing conflict checks, package list, data paths, SSC, monitor/session rules or backup semantics.
- Refresh current README and entry points; retain historical documentation as historical. Correct outdated regression assertion for GRAPHITE GTK CSS (intentionally added HF2), and icon log check for additional cursor sync entries.

## Scope and limitations

GTK3 parser checks cover the five global theme styles and four native SANDLINE application styles. Actual native GTK3 checkbox pixel checks cover Notes and global SANDLINE under Adwaita/Adwaita-dark. Other new states and GTK4, Qt and real graphical interaction are not yet independently rendered. The full PyGObject application cannot run here; user live check required. Qt remains per-application opt-in. No audit guarantee for third-party self-themed programs, portals, browser contents, sandboxed applications or every widget. No real APT install, privileged greetd migration, full security penetration test, or runtime CPU/RAM benchmark performed. The established theme switcher owns GTK links when switching; preserve/backup any independent custom GTK configuration first. No remote HEAD verification (DNS/web unavailable); no GitHub push. Historical license/asset redistribution review pending before final public release.

## Live acceptance checklist

1. Source checksum/doctor, conflict-free dry run and upgrade as desktop user. Close Notes and back up local data before install.
2. Select all five built-in themes; verify menu offers only complete themes, Waybar/icons/Fastfetch/cursor; return to SANDLINE. Reopen affected GTK apps after switching. Check no Hyprland config errors (`hyprctl configerrors`).
3. Notes: existing data, Notes/Tasks switching, new task, checked/unchecked/hover/focus/disabled indicators; search, autosave, export. Music: TIDAL checkbox, seek, playback, SONE and no unintended audio interruption. Systemmonitor: metrics and close. Control Center: routes and dialogs. Check standard GTK entry/selection/scale/radio/switch where applicable.
4. Firefox ESR via SSC wrapper, each palette after restart; existing CSS registry and settings. Do not re-adopt if existing setup works.
5. Qt5/Qt6: run `swirl-qt configure 5` and `swirl-qt configure 6` if installed, select Fusion and custom SwirlDesk-SANDLINE palette, apply; inspect representative apps launched via `swirl-qt run 5 PROGRAM` / `swirl-qt run 6 PROGRAM`. This is optional; note missing packages or unsupported apps separately.
6. Mobile/dock switching, expected monitor arrangement, Signal workspace 9 and VM workspace 10, logout/login and greetd without reinstall, lock, suspend/resume. Confirm no outstanding problems. Observe resource use under real workload; no extra widget background daemons should be active after closing widgets.
7. Clean Debian 13 VM fresh install with actual dependencies (if available); final publication also requires redistribution/license review and GitHub reconciliation. No final release until findings reviewed.

## Executed verification — RC1

All sixteen existing executable unittest suites completed successfully under an unprivileged user (native signal test under Xvfb); the three new inventory/menu tests also passed. Counts below include repeated inherited tests executed by separate suites, not unique test definitions.

| Suite | Passed executions |
|---|---:|
| Notes data/export | 12 |
| Notes view switches including real GTK signals | 5 |
| Music | 13 |
| System monitor | 11 |
| Control center | 6 |
| Monitor | 15 |
| Waybar | 12 |
| Session lifecycle | 7 |
| PNG Fastfetch | 7 |
| Firefox/GTK sync | 13 |
| Cursor hotfix | 6 |
| Greetd mock | 7 |
| Design, Qt wrapper and XCursor files | 18 |
| Icon suite including inherited theme tests | 19 |
| Theme defaults | 5 |
| Sandline including inherited theme tests | 13 |
| RC1 inventory/menu | 3 |
| Total | 172 |

Additional successful checks:

- Native GTK3 CSS parsing: five global theme files, four SANDLINE widget styles. Native checkbox pixel tests: Notes and global SANDLINE, each Adwaita and Adwaita-dark. Radio/switch/slider/focus rules parse; not individually visually verified.
- 88 Python files AST parsed, 117 shell files `bash -n`, 204 SVGs in themes parsed as XML. Inventory checks all five theme paths/settings/assets. No unmanifested files (manifest itself excluded by design).
- Exact HF2 `--fresh --no-packages` baseline, simulated active SANDLINE, RC1 dry-run, upgrade and repeat under isolated HOME as nobody. Existing note/completed task SQLite file byte-identical; private browser CSS/settings, SSC keybind, monitor rules, environment, both art files, other four theme directories and widget links verified.
- Independent RC1 fresh/repeat installer test, including unknown local keybind and active include conflict rejection. This is file-level installation, not APT or a real login.
- Source doctor 745 matching / 0 retained / 0 issues. Full old archive migration matrix (e.g. 1.0/1.1/1.2) not rerun. No claim of comprehensive security or performance verification.

Reproduce: `python -B master/test_rc1_inventory.py`; `xvfb-run -a python -B master/test_rc1_gtk.py`; `GTK_THEME=Adwaita-dark xvfb-run -a python -B master/test_notes_checkboxes.py --global`; `python -B master/test_rc1_upgrade.py /path/to/extracted/1.4.0-test.9-HF2` and `python -B master/test_monitor_upgrade.py` (normal user). See individual scripts for other suites.
