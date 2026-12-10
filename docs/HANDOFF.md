## 1.4.2 — SANDLINE Waybar layout (2026-12-10)

The maintainer accepted the 1.4.2-test.1 layout and requested publication. Exact SHA256-verified preview promoted with version and documentation changes only; manifest refreshed. Music and Notes stay together immediately after SANDLINE and before workspaces. SUPER + M/N, independent click actions, labels and geometry are unchanged. No new dependencies, assets, database or installer changes. The user acceptance covers the layout, not a new full independent graphical regression. Publication of 1.4.1 remains unconfirmed; provide separate cumulative patches from exact 1.4.0 and 1.4.1 sources. Use the patch matching the clean main checkout, validate before commit, and never force-push or overwrite a tag. Historical asset/license clearance remains open. See WAYBAR_UTILITIES_AUDIT.md and PUBLICATION.md. No remote verification or push performed here.

## 1.4.2-test.1 — SANDLINE utility placement (2026-12-10)

The maintainer confirmed 1.4.1-test.2 worked and subsequently requested Music and Notes either before CPU or before workspaces. Chosen layout: SANDLINE, MUSIC, NOTES, workspaces, flexible center, right-side system group. The buttons retain their verified geometry, positive margins, actions, tooltips and SANDLINE-only SUPER + M/N shortcuts. Only the module order changes at runtime (CSS comment adjusted). No new dependencies, other theme, installer, monitor, SSC, Firefox, personal SQLite or artwork changes. Baseline: verified 1.4.1 source archive; publication of 1.4.1 itself is not confirmed, so use a separate test version rather than overwrite any published tag. No remote verification or push. Actual Waybar hitboxes and layout on dock/mobile monitors remain to be tested. Historical license/asset clearance remains open.

Executed: 42/42 targeted tests (layout/shortcuts 5, Waybar 12, Music 13, Notes 12); exact 1.4.1 and 1.4.1-test.2 dry-run, upgrade and repeat as nobody passed, including SQLite byte preservation, private configuration, SSC, all other themes and both desert assets. Source Doctor 752/752. No graphical Waybar run performed.


## 1.4.1 — SANDLINE maintenance release (2026-12-10)

The maintainer reported that TEST 2 now works and requested GitHub publication. Final promotion of the exact SHA256-verified TEST 2 source: version and documentation only, with regenerated manifest. Music and Notes stay adjacent after workspaces, equal-width labelled controls with independent click actions; CPU and other system modules remain on the right. SANDLINE-only SUPER + M (Music) and SUPER + N (Notes) with tooltip and help entries. Other themes, widgets, installer, personal notes database, SSC, Firefox, monitor profiles and dependencies remain unchanged. The maintainer's general live confirmation is not an independent per-output or per-shortcut check. TEST 2 recorded 42 successful targeted tests, native GTK3 CSS parsing and repeatable upgrades from 1.4.0 and TEST 1. See WAYBAR_UTILITIES_AUDIT.md for historical results and limitations. GitHub HEAD and licensing/asset clearance remain unverified; publish via SSH only after review. No new or changed artwork in 1.4.1. No push performed by the preparation environment.

Final promotion checks executed: 42/42 targeted tests rerun (layout/shortcuts 5, Notes 12, Music 13, Waybar 12). Exact 1.4.0 and TEST 2 archive upgrades and repeated upgrades passed as unprivileged user, including SSC, private environment/dock/Firefox files, byte-identical SQLite data, both desert assets and other theme files. Local cumulative patch applied to a synthetic Git commit of the complete verified 1.4.0 tree, including the historically tracked `matrix-support/settings/controller.old`; Source Doctor 752/752 and staged whitespace check passed. The remote repository was not accessed; local Git simulation is not remote verification. No functional runtime changes since TEST 2; only version, documentation, manifest and the upgrade test's accepted baselines changed.

## 1.4.1-test.2 — Adjacent SANDLINE utility buttons (2026-12-10)

Based on the SHA256-verified 1.4.1-test.1 archive. At the maintainer's request, Music and Notes now sit next to each other after the workspaces on the left, with matching minimum content widths, padding and height, 4px combined inner margin and larger outer margins. CPU and the remaining system modules stay on the right; the flexible center and title limit are retained. `SUPER + M` opens Music and `SUPER + N` opens Notes only in SANDLINE. Existing `SUPER + SHIFT + M` (notifications) and shared keybinds remain unchanged. Tooltips and shortcut help reflect both bindings. No new dependencies, no changes to widget implementations, database, Firefox/SSC, monitors or other themes. Live Waybar hitboxes and private keybind conflicts still require verification. Remote HEAD not checked, no push. See WAYBAR_UTILITIES_AUDIT.md.

Executed: 42/42 targeted tests, native GTK3 CSS parser, Bash syntax, upgrades and repeated upgrades from both FINAL and TEST 1 (including private data checks); live acceptance remains open. See WAYBAR_UTILITIES_AUDIT.md.

## 1.4.1-test.1 — SANDLINE Waybar utility usability (2026-12-10)

The maintainer reported all RC1 live checks passing, published 1.4.0, and later reported that the Notes button between Music and CPU could not be clicked. Exact SHA256-verified final publication archive used; remote HEAD has not been independently checked. Notes moves to the left after workspaces; Music remains right. Both use labelled, padded, bordered buttons with hover contrast, CPU gets a small left inset. Center title limited to 22 characters and `fixed-center: false` to favor flexible layout. `SUPER + N` opens Notes only with SANDLINE active; no packaged binding conflict found; local external bindings must be checked. `SUPER + SHIFT + N` remains display-name setup. Shortcut help and tooltip updated. No edits to shared keybinds, installer, database, player code, other theme files, Firefox/SSC, monitors or dependencies. Actual Waybar click allocation and Hyprland runtime not reproduced; live acceptance on dock/mobile monitors required. This is a maintenance preview, not a new public tag. See [Waybar utilities audit](WAYBAR_UTILITIES_AUDIT.md) for executed tests and live acceptance.

## 1.4.0 — release preparation (2026-12-09)

Base: verified RC1 archive SHA256 `cdd3e0b9fdac7eb5ec0984393d3e16ce1e009458e16564b80aead20f78a8c442`. Maintainer reported 21/21 successful live acceptance checks (including Qt5/Qt6, all five themes, monitor dock/mobile, SSC Firefox, all three widgets, login and lock). This is user-reported, not an independently witnessed system run. No runtime, package-list, artwork or installer changes; only version, public-facing documentation and regenerated manifest. Historical first-name references generalized for publication. Feature freeze continues. Prepared source is not published or cleared for redistribution; no project LICENSE in supplied archive, historical assets need provenance and permission review, current GitHub HEAD not independently retrievable. Pristine Debian APT and independent resource benchmarks remain unverified. See PUBLICATION.md and ASSET_REVIEW.md. Original 1.3.1 Git archive identifies commit `a21316f4fe1234d96e58ffd93b934ca20924abdb`; reconcile remote via SSH before importing. No force push or history rewrite. All earlier entries are historical.

## 1.4.0-rc.1 — feature freeze / quality assurance (2026-12-09)

Exact SHA256-verified TEST 9-HF2 archive; user confirmed the Notes color fix. SANDLINE general GTK3/GTK4 accent controls and music checkbox styled, complete-theme-only menu, include-safe installer ordering. No new functionality, dependencies, data schema, other four theme assets, artwork, Firefox/SSC, greeter or monitor rule changes. See [RC1 audit](RC1_AUDIT.md) for current test results, limitations and live acceptance. Prior entries describe historical releases; do not treat old next-step notes as current. Final release is blocked on live acceptance, Qt/fresh APT checks or explicit scope decisions, and publication review. Remote HEAD unavailable; no push.

## 1.4.0-test.6-HF3 — Firefox local copy and tab contrast (2026-12-09)

Exact SHA256-verified HF2-PNG2 baseline. User approved PNG Fastfetch and wallpaper; Firefox local CSS test made menus appropriate after manual dark appearance, with poor active-tab contrast. User subsequently approved the manual CSS fine-tuning. All five browser palettes now have explicit readable selected/visuallyselected tabs, accent line and muted inactive labels; SANDLINE adopts warm graphite browser chrome. Firefox's own dark appearance preference remains manual; webpage colors (including ChatGPT) are not controlled. No changes to SSC, Firefox security preferences, user.js, prefs.js, browser policies, Firefox process lifecycle, PNG assets, monitor rules or greeter.

New local-copy CLI: `swirl-firefox enable PROFILE` creates an owned profile-local CSS or migrates the exact HF2 symlink; `adopt PROFILE` explicitly backs up an existing regular private CSS before replacing it; `status PROFILE` checks registration and content checksum; `sync` refreshes explicitly registered, unchanged copies from the selected theme at theme selection/login; `disable PROFILE` removes only recognized CSS, leaves backups for manual restoration. Registry under SwirlDesk state, never shipped; no profile scan, no automatic conversion of private CSS. No additional packages. See FIREFOX.md. User must close Firefox before enable/adopt/disable, retain the enabled custom stylesheet preference, and restart after theme changes. Existing manual dark setting remains intact. GitHub HEAD unavailable; no push. Next: live test Firefox ESR + SSC, all-theme changes and re-login; then TEST 7 system monitor. Qt and full regression still open. Historical statements below describe earlier releases, not current behavior.

## 1.4.0-test.6-HF2-PNG2 — SANDLINE wallpaper (2026-12-09)

Exact SHA256-verified PNG1 baseline. The maintainer approved the live Fastfetch PNG appearance and requested a matching desktop wallpaper. Replace only the managed SANDLINE default `wallpapers/Sandline/dune-horizon.jpg` with the newly generated desert artwork, converted from the original 1672x941 PNG to 2560x1440 JPEG (resampled, not native 1440p). Keep its path so SANDLINE theme selection, saved managed wallpaper path, and Hyprlock use the replacement without config edits. Installer backs up the old managed file; existing personal copies under Bilder/Wallpapers and custom wallpaper state are not overwritten. Re-select SANDLINE to refresh the running swaybg; existing fill mode may crop on 16:10. Fastfetch image, Firefox/SSC, other themes, monitor config and greeter unchanged. Firefox HF3 still open. No remote push. Local graphical desktop and lock-screen verification remain pending.

## 1.4.0-test.6-HF2-PNG1 — SANDLINE PNG visual test

Focused build from exact verified HF2. Approved desert artwork is a local transparent PNG, with real Fastfetch data and automatic `swirlfetch` image selection in local Kitty. All text configurations remain unchanged, and non-Kitty/explicit calls fall back to text. See `docs/SANDLINE_PNG.md`. Seven targeted tests and exact HF2 dry-run/upgrade/repeat passed; SSC keybind, private environment and Firefox CSS preserved. Visual live test pending. Firefox HF3 remains open, no SSC or Firefox-profile changes. No new dependencies or remote push.

## 2026-12-09 — 1.4.0-test.6

## 1.4.0-test.6-HF1 — 2026-12-09

The maintainer reported TEST 6 SANDLINE cursor falling back to Hyprland's blue cursor. Adwaita worked; the installed local-share symlink and XCursor file were present. The additional `~/.icons/SwirlDesk-Sandline-Cursors` symlink to the existing local-share link fixed the cursor. User confirmed it also appeared after logging in again and moving over Waybar. This is user live feedback for the manual fix, not a live test of HF1 or of all TEST 6 features.

HF1 uses the exact SHA256-verified TEST 6 source. Installer and registration helper now support both icon locations, preserving equivalent chained aliases and private conflicting files. Both destinations are checked by the runtime helper before creating either link. The managed Hyprland configuration loads the theme cursor after common environment defaults; local environment.conf, monitor rules, SSC keybind and all cursor assets remain unchanged. Existing login initialization is retained and failures logged in startup.log. No native Hyprcursor, additional packages, greeter changes, or system configuration changes. Other themes retain their declared cursor assets; all-theme runtime switching and new-app environment propagation still need live testing. Existing sessions may retain cached pointer surfaces until a client requests a new cursor; relogin is recommended. Customized main Hyprland includes remain protected by the installer conflict guard.

Validation: six isolated cursor hotfix tests and seven session lifecycle tests passed. Exact TEST 6 dry-run, upgrade and repeat passed as nobody both with and without the manual alias, retaining private environment, monitor rule and SSC wrapper. Source integrity checked. Graphical Hyprland/GTK/Qt and full regression suite not run for HF1. GitHub HEAD unavailable (DNS failure); no push. Next: confirm HF1 and cursor across all themes, then TEST 7 system monitor. Qt live tests remain open unless separately confirmed.

Use exact TEST 6 archive + SANDLINE_DESIGN.md and VALIDATION.md. TEST 5 live confirmed by user. Next: TEST 6 live checks then TEST 7 systemmonitor. No push, no Greetd reinstall, no SSC modifications.

# 1.4.0-test.2 — SSC Firefox compatibility (2026-12-09)

Owner dry-run on test.1 stopped without changes: local keybinds.conf differs only in `$browser = /usr/local/bin/ssc-firefox` instead of `$browser = firefox`. Preserve this exact byte-level variation on upgrade, without modifying the default source binding. Other unknown edits, symlinks and obsolete monitor configurations still trigger the existing guards. No SSC, theme, monitor or system changes. Next: source doctor, dry-run, upgrade only without conflicts, verify wrapper binding, select SANDLINE and test visually. GitHub HEAD not independently verified; no push.

---

# SwirlDesk 1.4.0-test.1 — SANDLINE Core

2026-12-09 · TEST, not production-approved. Base: supplied 1.3.1 archive, commit comment a21316f4fe1234d96e58ffd93b934ca20924abdb; original source doctor 530/530. Current remote HEAD could not be independently retrieved.

Fifth selectable desktop theme: `swirldesk-sandline`. Own 21-line, three-color text dune Fastfetch logo and real Fastfetch modules, Kitty, native Fuzzel, Waybar, Hyprland decorations, Dunst, GTK3/4 CSS, small icon overlay, Hyprlock, and original procedural landscape wallpaper. Use Super+Shift+T. Existing active theme remains selected on upgrade; normal session startup and monitor configuration remain unchanged. No new package, root action, service or dependency introduced. SANDLINE uses existing generic Control Center. Existing greeter untouched: AUTO currently falls back to FIELD for SANDLINE; fixed palette remains unchanged. Qt, notes, desktop widgets and dedicated login palette are later phases. No actual graphical session validation; Fastfetch installed-version compatibility needs live test.

Fastfetch dispatch: `swirlfetch` and managed `~/.config/fastfetch/config.jsonc` link switch with theme; private standalone file or external link preserved. Nerd Font icons require existing font; fallback: `fastfetch --config ~/.config/swirldesk/themes/swirldesk-sandline/fastfetch/plain.jsonc`. New Kitty windows and newly started GTK apps are the intended first validation. No autostart windows.

Upgrade: separate extracted source, normal user, `./bin/swirldesk-doctor --source`, `./install.sh --upgrade --no-packages --dry-run`, then only if no conflict `./install.sh --upgrade --no-packages`. Keep prior archive and private backup. Switch back to previous theme via Super+Shift+T if appearance is wrong. Do not copy over installed tree or force conflicts.

---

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


## 1.4.0-test.4 — 2026-12-09
Supersedes flawed TEST 3; based on exact TEST 2, not reconstructed 1.3.1. Preserve SSC wrapper, SANDLINE wallpaper/lock/Fastfetch and monitor profiles. Fastfetch hex colors replaced by equivalent ANSI RGB. All five themes synchronize icon selection; new Debian/Graphite place/device overlays; existing FIELD/MATRIX retained. Greetd SANDLINE is optional and separately installed via greet-theme-install.sh check/install; no PAM/config/session/service change. Existing fixed mode retained. TEST 3 is not a supported upgrade baseline; conflicts must stop. No graphical or real greetd validation.


## 1.4.0-test.5 (2026-12-09)
TEST 4 user-confirmed 8/8 core checks. Exact TEST 4 baseline; native SANDLINE Control Center added with read-only telemetry and delegated actions, theme-scoped window rule and three GSettings dependencies. No SSC, monitor logic, greetd or existing theme asset changes. See SANDLINE.md and VALIDATION.md. Graphical live test pending; no GitHub push. Next: live test control center and then Qt/cursor/prompt.


## 1.4.0-test.6-HF2 — 2026-12-09
User confirmed TEST 4 (8/8) and TEST 5 (10/10) live checks; TEST 6 manual cursor alias fixed the cursor after relogin/pointer update, not an explicit HF1 live acceptance. User reports white Firefox system theme and blue context menus and requested all five Firefox palettes. Exact verified HF1 baseline; no remote HEAD available. New optional `swirl-firefox` profile-specific symlink (explicit opt-in only) loads the active theme's local UI stylesheet on Firefox restart. No prefs.js/user.js/policy/SSC changes, no automatic browser process actions, no extension or signing changes. Existing CSS and foreign links refused. GTK per-theme environment include follows general defaults; GSettings GTK theme and dark appearance sync on selection/login. DEBIAN/GRAPHITE add menu/selection GTK CSS; local environment file kept but GTK_THEME superseded by active theme. See FIREFOX.md for activation, undo, sandbox and Firefox-version caveats. Live Firefox/GTK tests, Qt tests and full regression still open; next TEST 7 system monitor after live acceptance.

HF2 final validation: 53 tests passed (8 profile/GTK, 6 cursor, 7 session, 5 theme defaults, 15 monitor, 12 Waybar), exact HF1 upgrade and repeat passed, CSS syntax checked. Source 718 managed files. Actual Firefox ESR/release UI and SSC sandbox path accessibility remain to be tested. No browser binaries or real Hyprland available. No push. Do not mark HF2 or Qt live accepted without user confirmation.


## 1.4.0-test.7 — SANDLINE System Monitor

Baseline: exact SHA256-verified 1.4.0-test.6-HF3 archive. The maintainer reported Firefox now fits (positive live feedback, not separate validation of every theme or SSC security property). PNG Fastfetch and wallpaper retained. Qt live check remains open. GitHub URL could not be opened; no remote HEAD verification or push.

New native GTK3/Cairo on-demand system monitor (`swirl-system`): CPU counter deltas, RAM MemAvailable, physical network RX/TX byte counter deltas, root filesystem usage, selected CPU hwmon/thermal sensor, battery/AC and uptime. 60 bounded samples at approximately one second, graphs reset on reopening, gap for missing data, network graph auto-scales. No logging of telemetry, network calls, background service or autostart. GTK application ID enables single instance in a normal D-Bus session; closing/Escape or switching away from SANDLINE ends the application. Movable floating window, no workspace pinning. SANDLINE Waybar CPU/RAM/disk left-click opens it; right-click retains btop. Overview of native Control Center adds a separate launcher and retains btop. Existing package core already includes GTK3 and python3-gi-cairo; on no-packages upgrades install missing packages manually if needed. Other themes, monitor config, session, greeter, SSC and Firefox unchanged. No writes to /proc or /sys. Network totals include physical interfaces only, no tunnel/bridge double-counting; unsupported sensors show N/A. No CPU/GPU process management. Next: live test system monitor, then TEST 8 music widget.


## 1.4.0-test.8 — SANDLINE Music

TEST 7 user-confirmed 10/10 live tests; TEST 8 is built on exact SHA256-verified TEST 7. SANDLINE Music native GTK3 MPRIS controller via `swirl-music`, Waybar music note and Control Center Audio. SONE preferred in AUTO among playing players; manual override, local cover and optional TIDAL CDN cover. No audio backend changes or new packages. See SANDLINE_MUSIC.md. Qt and full regression still open. Next: live test with SONE, then TEST 9 Notes & Tasks; no remote HEAD available or push.

## 1.4.0-test.9 — SANDLINE Notes & Tasks (2026-12-09)

TEST 8 user-confirmed 13/13 live checks with SONE. TEST 9 uses the exact SHA256-verified TEST 8 archive; remote GitHub HEAD unavailable, no push. New on-demand GTK3 notes/tasks editor via `swirl-notes`, SANDLINE Waybar and Control Center; floating window, local SQLite v1 outside managed config, autosave, categories/search, pinned entries, task completion, Markdown source and non-overwriting export. No new package, network, sync or background service. Other four themes, SONE controller, system monitor, Fastfetch artwork, wallpaper, SSC and Firefox untouched. See SANDLINE_NOTES.md. Next: TEST 9 live check, then RC regression, including Qt and all five themes.

## 1.4.0-test.9-HF1 — Notes view-switch fix (2026-12-09)

User reported that clicking Aufgaben returned to Notizen in TEST 9. Native GTK3 signal test reproduced `Gtk.ToggleButton.set_active()` emitting `clicked`, causing recursive view changes in the original handler. The two view selectors are now ordinary GTK buttons with an explicit `view-active` CSS class, driven by `kind`; switching saves pending edits first, failed saves retain the existing view, and clicking the already active view is a no-op. No database schema, data path, widget launcher, theme, package or security changes. Exact SHA256-verified TEST 9 archive is the baseline. Five new view tests (including actual GTK3 button signals via ctypes/Xvfb) and twelve existing notes tests passed. Full PyGObject application UI is not tested here; user live check required before RC. No remote HEAD verification or push for this isolated hotfix.

HF1 upgrade validation: exact TEST 9 dry-run, upgrade and repeat as unprivileged user passed; existing SQLite note and completed task byte-identical, SSC keybind, private config and art retained. Source doctor 739/739.

## 1.4.0-test.9-HF2 — Notes checkbox colors (2026-12-09)

The maintainer confirmed HF1 view switching works and reported blue task checkboxes. Exact SHA256-verified HF1 archive used. Notes application CSS now explicitly styles the GTK3 `checkbutton check` node: coyote border for unchecked, sand fill and dark native check mark for checked, hover/focus and muted disabled states, plus indeterminate state. Scope is `.sand-notes` only (including Anheften, Erledigt and Erledigte ausblenden); no global GTK palette, data/schema, installer logic, dependencies or other widget changes. Native GTK3 CSS parsing and pixel checks passed under Xvfb with Adwaita and Adwaita-dark for unchecked, checked and disabled states. 12 SQLite/export and 5 view-switch tests passed. Full PyGObject application and actual Hyprland display remain untested; hover/focus not independently rendered. No remote HEAD check or push for this isolated change. Next: user confirms colors, then RC1 and outstanding full regression/Qt live checks.

HF2 upgrade verification: exact HF1 dry-run, upgrade and repeat as nobody passed; SQLite database byte-identical; SSC, private config, other themes and art retained. Source doctor 741/741.
