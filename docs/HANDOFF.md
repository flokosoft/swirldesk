# 1.3.1 — publication handoff (2026-12-06)

Authoritative release candidate: 1.3.1, promoted from the owner-tested 1.3.1 TEST with runtime unchanged. Read README, SESSION_LIFECYCLE, HYPRLAND_ONLY, VALIDATION and PROJECT_STATE first. The last confirmed GitHub version is 1.1.2; independent remote access was unavailable. The cumulative update is staged in a clean clone only, after validating the exact expected Git tree. No local installed state or secrets belong in Git. Owner must review assets and staged deletions, commit and push. No new system-level changes are necessary on the working desktop. Do not start new architectural work without a concrete need. Full crash recovery, fresh APT, graphical coverage and actual completion of OS package cleanup remain unverified.

---

# 1.3.1 TEST

Read SESSION_LIFECYCLE.md. User log confirms ordered logout produced Settings ready in ~1s. Implemented shared logout and startup reset; no systemd/UWSM migration yet. Next: live upgrade and three normal logout/login cycles, check portal functions and all themes, then decide on further session management and GitHub release.

---

# 1.3.0 TEST

1.3.0 TEST is current; read HYPRLAND_ONLY.md before use. Source retirement and startup mitigation; do not follow obsolete Plasma installation instructions. User confirmed 1.2.0 greeter login worked, not exhaustive test. Live validation and explicit package-removal review pending.

---

# 1.2.0 TEST — optional GREET theme integration

User confirmed 1.1.3 HF1 works. This archive is the new candidate; no GitHub write. Existing FIELD greeter migration only, system installation and real login/restore remain open. See GREET.md. Monitor/Waybar/visual defaults unchanged. GitHub remote could not be independently retrieved; source from verified 1.1.3 HF1 archive.

# 1.1.3 TEST HF1 — Nord wallpaper correction

Use the HF1 archive of 1.1.3 TEST. User corrected the wallpaper path to `wallpapers/WaveWNord/wave-Dark-nord-debian.jpg`. Reselect DEBIAN or GRAPHITE after upgrade; existing valid cached wallpaper is retained until explicit selection.

# SwirlDesk 1.1.3 TEST — current handoff

User reported successful 1.1.2 publication, GRAPHITE selection error, and stale DEBIAN/GRAPHITE wallpaper. Fix missing GRAPHITE cursor configuration and legacy options; set shared default wallpaper, preserve valid custom cache during restore. Existing Waybar config and CSS per theme unchanged. Upgrade from separate release directory, reselect active theme to apply new default; test all four themes and dock changes. Greetd theming still pending, not included. Do not publish until user confirms live results. No GitHub write performed.

# SwirlDesk 1.1.2 — publication handoff

2026-12-06: user confirmed 1.1.2 works, reported a transient slow MATRIX login that did not recur even after reboot, and requested GitHub publication. Promote tested code unchanged; no startup performance fix. Full graphical test matrix, fresh Debian/APT and optional Plasma validation not independently completed. Publication patch targets the original handoff commit d8f9c92e8a70fe61d76f7a968e0cefefa3a327e1; remote HEAD must be verified before applying. Next feature: optional theme-aware greetd/tuigreet, separate from 1.1.2; preserve authentication and recovery TTY. No system greeter changes in this release.

# SwirlDesk 1.1.2 TEST — current handoff

2026-12-06: user confirmed 1.1.1 upgrade after manual FIELD config reconciliation. DEBIAN Waybar disappeared once after undock/reconnect, later not reproducible. The monitor manager was absent despite the correct exec-once. Manually started 0.3 processed three dock/undock cycles in DEBIAN/FIELD without recorded failure; actual initial exit cause unknown. This release adds recoverable layout/IPC errors, bounded reconnect and UI retry, rolling diagnostic log. Live 1.1.2 verification required. No GitHub push.

# SwirlDesk 1.1.1 TEST — current handoff

2026-12-06: 1.1.0 dry-run accepted; user reported FIELD shows 18 workspace buttons after docking and duplicate Waybars after SIGUSR2. Manual removal of persistent-workspaces and full stop/start fixed the reported symptoms. 1.1.1 incorporates these fixes; real 1.1.1 upgrade, repeated dock/undock in all themes and graphical checks still pending. Use this archive, not historical overlays. No GitHub push.

# SwirlDesk 1.1.0 TEST — authoritative handoff

2026-12-06: use this source, MONITORS.md, PROJECT_STATE.md, VALIDATION.md, RELEASE_NOTES.md and INSTALLATION.md. Local v0.2 integration works per user. Final master upgrade and fresh install require live verification; do not claim final release. Base Git commit d8f9c92e8a70fe61d76f7a968e0cefefa3a327e1. Preserve private local JSON/conf. Next: backup, dry-run, apply while logged out, source/installed doctor, dock/undock, visual/workspace/GTK/lock/suspend tests, review Git diff and only then commit/push. See MONITORS.md for retired files and migration constraints.

## Historical 1.0.0 handoff

Stand: 2026-11-28. This is the entry point for a new chat or developer with no prior conversation. The clean source tree in this package is authoritative. The installed ThinkPad may contain additional local changes deliberately excluded from the release. Do not reconstruct from snippets or replay historical overlay packages.

## Start here

1. Read `README.md`, `docs/PROJECT_STATE.md`, `docs/DECISIONS.md`, `docs/DEVELOPMENT.md`, `docs/INSTALLATION.md`, `docs/CHANGELOG.md`, `docs/VALIDATION.md` and `docs/RELEASE_NOTES.md`.
2. Verify release SHA256 externally; extract to a separate directory; run `./bin/swirldesk-doctor --source`. Do not modify the working user's installation to investigate.
3. For live problems request `swirldesk-doctor`, applicable component doctor, actual Hyprland/Plasma/Waybar versions, and relevant local file diffs. Never request secrets. For new releases use the clean checkout as starting point, compare changed files, regenerate manifest retaining known historical signatures, run regression tests and update docs.
4. On an existing installation use the separate release tree's `./install.sh --upgrade --no-packages --dry-run` then `./install.sh --upgrade --no-packages` if conflict-free. No historical enable scripts. Preserve local monitor/keybind/shell settings and runtime state. No force override.

## Architecture and accepted behavior

- Debian 13, modern Hyprland (configuration expects >=0.53 Hyprlang syntax), optional KDE Plasma 6. Four Hyprland themes (`themes/swirldesk-{debian,graphite,field,matrix}`); shared core `hypr/`, `scripts/`, `bin/`. Theme switch via Super+Shift+T, control via Super+Space. Ten Hyprland workspaces; Signal 9, Windows VM 10, presentation intended on 7/8 subject to local configuration. FIELD Plasma has six workspaces, with its separate KWin engine.
- FIELD Hyprland v1.2; FIELD Plasma v0.9.3.7: live-confirmed shortcut conflict resolution and direct Signal/Bitwarden monochrome QML override. Do not reregister or rebuild on routine master upgrades.
- MATRIX Hyprland v0.9.1: digital appearance, scroll fix, CLEAN/CODE RAIN/Soft CONSTRUCT, optional rain, ES 3.00 CRT, intro/exit, idle visualization, local audio, settings/presets. User reported positive live results during development. Screensaver is not authentication; Hypridle/Hyprlock remain authoritative. Effects remain opt-in/AC-gated where implemented.
- MATRIX Plasma v0.6.0: independent palette/profile/restore; user accepted the development stand. Full native KDE activation on clean system still unverified. Do not conflate Hyprland and Plasma state.
- Fonts external: JetBrainsMono Nerd Font; never package font files. Git history, personal runtime state, credentials, generated backups excluded. GitHub source backup is maintained by user; no push performed here.

## Release lineage and status

RC1 consolidated original source + FIELD Plasma 0.9.3.4–0.9.3.7 and MATRIX 0.1.0–0.9.1. RC1 live dry-run caught 24 historical FIELD aliases (regular release copies vs likely live symlinks) and a local package list. RC2 preserves only explicitly mapped content-identical safe aliases and local regular package list. User confirmed RC2 dry-run and actual upgrade successful, no conflicts. Final 1.0.0 promotes that baseline without theme/installer logic changes; adds documentation and inventory doctor. Fresh real Debian APT install, full new Plasma activation, final 1.0.0 upgrade and systematic battery/multimonitor checks remain open. See validation document for prior versus newly executed checks.

## Next work

Recommended: validate final upgrade and fresh Debian 13 VM before broad distribution; then branch for 1.1.0. Keep regressions in mind: German KWin Meta+Shift+2, Meta+B PowerDevil, Plasma tray QML 6.3.5, GTK scrollbar, ES 3.00 shader link, AC and theme exit cleanup. Waybar 0.12 app-owned colored tray pixmaps remain a known limitation; do not silently replace system Waybar. No automatic shader failure recovery beyond existing behavior. Future theme work should be additive; avoid rewriting shared core without a clear need.
