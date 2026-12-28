## 1.7.1 — FLIGHTDECK consistency (2026-12-28)

Promotes the exact maintainer-accepted FLIGHTDECK HF1 runtime files. GTK3
context-menu states (including Thunar), GTK4 popovers, selection, indicators
and hover follow the slate/cyan palette. The optional greetd/tuigreet
integration supports seven themes; AUTO follows FLIGHTDECK and FIXED stays
unchanged. Explicit opt-in system migration recognizes the previous launcher,
backs it up separately, installs the palette, and provides rollback. No
PAM, service, session, Waybar, package, artwork or other theme changes.
Maintainer confirmed the requested live corrections; no independent full
public GUI/APT/console validation is claimed. See GREET.md and VALIDATION.md.

## 1.7.0 — FLIGHTDECK (2026-12-27)

Seventh desktop theme; shared original wing mark, aviation wallpaper, compact native Control Center, full palette and icon integration. Accepted design from test.1/test.2 consolidated in the release tree. Optional Waybar backport remains byte-identical. Earlier entries are historical.

## 1.6.0 — unified desktop and tray (candidate)

Consolidates the previous desktop maintenance work and unified icons. Six complete theme palettes, consistent Music/Notes access, shared native widgets, original brand-neutral T-SERIES art and 1,755 SVGs. Waybar 0.16.0 is an optional Debian 13 amd64 backport, not an automatic package replacement.

NetworkManager retains its own changing icon name and native menu; Signal, Nextcloud and Bitwarden use named theme glyphs. A fixed glyph is not an unread-count or status indicator. App-specific badge/attention behavior is not guaranteed. Waybar 0.12 continues with application-supplied tray icons.

Existing unknown local changes are protected by installer conflict checks. The release tree is not a copy of an installed desktop. See INSTALLATION.md. The integrated public candidate needs maintainer review before publication; earlier private live results do not constitute a full public edition live acceptance.


## 1.4.2 — SANDLINE Waybar layout (2026-12-10)

The maintainer accepted the 1.4.2-test.1 layout and requested publication. Exact SHA256-verified preview promoted with version and documentation changes only; manifest refreshed. Music and Notes stay together immediately after SANDLINE and before workspaces. SUPER + M/N, independent click actions, labels and geometry are unchanged. No new dependencies, assets, database or installer changes. The user acceptance covers the layout, not a new full independent graphical regression. Publication of 1.4.1 remains unconfirmed; provide separate cumulative patches from exact 1.4.0 and 1.4.1 sources. Use the patch matching the clean main checkout, validate before commit, and never force-push or overwrite a tag. Historical asset/license clearance remains open. See WAYBAR_UTILITIES_AUDIT.md and PUBLICATION.md. No remote verification or push performed here.

## 1.4.2-test.1 — SANDLINE utility placement (2026-12-10)

The maintainer confirmed 1.4.1-test.2 worked and subsequently requested Music and Notes either before CPU or before workspaces. Chosen layout: SANDLINE, MUSIC, NOTES, workspaces, flexible center, right-side system group. The buttons retain their verified geometry, positive margins, actions, tooltips and SANDLINE-only SUPER + M/N shortcuts. Only the module order changes at runtime (CSS comment adjusted). No new dependencies, other theme, installer, monitor, SSC, Firefox, personal SQLite or artwork changes. Baseline: verified 1.4.1 source archive; publication of 1.4.1 itself is not confirmed, so use a separate test version rather than overwrite any published tag. No remote verification or push. Actual Waybar hitboxes and layout on dock/mobile monitors remain to be tested. Historical license/asset clearance remains open.

## 1.4.1 — SANDLINE maintenance release (2026-12-10)

The maintainer reported that TEST 2 now works and requested GitHub publication. Final promotion of the exact SHA256-verified TEST 2 source: version and documentation only, with regenerated manifest. Music and Notes stay adjacent after workspaces, equal-width labelled controls with independent click actions; CPU and other system modules remain on the right. SANDLINE-only SUPER + M (Music) and SUPER + N (Notes) with tooltip and help entries. Other themes, widgets, installer, personal notes database, SSC, Firefox, monitor profiles and dependencies remain unchanged. The maintainer's general live confirmation is not an independent per-output or per-shortcut check. TEST 2 recorded 42 successful targeted tests, native GTK3 CSS parsing and repeatable upgrades from 1.4.0 and TEST 1. See WAYBAR_UTILITIES_AUDIT.md for historical results and limitations. GitHub HEAD and licensing/asset clearance remain unverified; publish via SSH only after review. No new or changed artwork in 1.4.1. No push performed by the preparation environment.

## 1.4.1-test.2 — Adjacent SANDLINE utility buttons (2026-12-10)

Based on the SHA256-verified 1.4.1-test.1 archive. At the maintainer's request, Music and Notes now sit next to each other after the workspaces on the left, with matching minimum content widths, padding and height, 4px combined inner margin and larger outer margins. CPU and the remaining system modules stay on the right; the flexible center and title limit are retained. `SUPER + M` opens Music and `SUPER + N` opens Notes only in SANDLINE. Existing `SUPER + SHIFT + M` (notifications) and shared keybinds remain unchanged. Tooltips and shortcut help reflect both bindings. No new dependencies, no changes to widget implementations, database, Firefox/SSC, monitors or other themes. Live Waybar hitboxes and private keybind conflicts still require verification. Remote HEAD not checked, no push. See WAYBAR_UTILITIES_AUDIT.md.

## 1.4.1-test.1 — SANDLINE Waybar utility usability (2026-12-10)

The maintainer reported all RC1 live checks passing, published 1.4.0, and later reported that the Notes button between Music and CPU could not be clicked. Exact SHA256-verified final publication archive used; remote HEAD has not been independently checked. Notes moves to the left after workspaces; Music remains right. Both use labelled, padded, bordered buttons with hover contrast, CPU gets a small left inset. Center title limited to 22 characters and `fixed-center: false` to favor flexible layout. `SUPER + N` opens Notes only with SANDLINE active; no packaged binding conflict found; local external bindings must be checked. `SUPER + SHIFT + N` remains display-name setup. Shortcut help and tooltip updated. No edits to shared keybinds, installer, database, player code, other theme files, Firefox/SSC, monitors or dependencies. Actual Waybar click allocation and Hyprland runtime not reproduced; live acceptance on dock/mobile monitors required. This is a maintenance preview, not a new public tag.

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

Focused build from exact verified HF2. Approved desert artwork is a local transparent PNG, with real Fastfetch data and automatic `swirlfetch` image selection in local Kitty. All text configurations remain unchanged, and non-Kitty/explicit calls fall back to text. See `docs/SANDLINE_PNG.md`. Seven targeted tests passed; visual live test pending. Firefox HF3 remains open, no SSC or Firefox-profile changes. No new dependencies or remote push.

## 2026-12-09 — 1.4.0-test.6

## 1.4.0-test.6-HF1 — 2026-12-09

The maintainer reported TEST 6 SANDLINE cursor falling back to Hyprland's blue cursor. Adwaita worked; the installed local-share symlink and XCursor file were present. The additional `~/.icons/SwirlDesk-Sandline-Cursors` symlink to the existing local-share link fixed the cursor. User confirmed it also appeared after logging in again and moving over Waybar. This is user live feedback for the manual fix, not a live test of HF1 or of all TEST 6 features.

HF1 uses the exact SHA256-verified TEST 6 source. Installer and registration helper now support both icon locations, preserving equivalent chained aliases and private conflicting files. Both destinations are checked by the runtime helper before creating either link. The managed Hyprland configuration loads the theme cursor after common environment defaults; local environment.conf, monitor rules, SSC keybind and all cursor assets remain unchanged. Existing login initialization is retained and failures logged in startup.log. No native Hyprcursor, additional packages, greeter changes, or system configuration changes. Other themes retain their declared cursor assets; all-theme runtime switching and new-app environment propagation still need live testing. Existing sessions may retain cached pointer surfaces until a client requests a new cursor; relogin is recommended. Customized main Hyprland includes remain protected by the installer conflict guard.

Validation: six isolated cursor hotfix tests and seven session lifecycle tests passed. Exact TEST 6 dry-run, upgrade and repeat passed as nobody both with and without the manual alias, retaining private environment, monitor rule and SSC wrapper. Source integrity checked. Graphical Hyprland/GTK/Qt and full regression suite not run for HF1. GitHub HEAD unavailable (DNS failure); no push. Next: confirm HF1 and cursor across all themes, then TEST 7 system monitor. Qt live tests remain open unless separately confirmed.

SANDLINE original XCursor overlay, Starship prompt with private-file guard, optional per-app Qt5/Qt6 palette integration; new Qt actions in Control Center. Existing Greetd/SSC/monitor configs untouched.

# 1.4.0-test.2 — SSC Firefox compatibility (2026-12-09)

Owner dry-run on test.1 stopped without changes: local keybinds.conf differs only in `$browser = /usr/local/bin/ssc-firefox` instead of `$browser = firefox`. Preserve this exact byte-level variation on upgrade, without modifying the default source binding. Other unknown edits, symlinks and obsolete monitor configurations still trigger the existing guards. No SSC, theme, monitor or system changes. Next: source doctor, dry-run, upgrade only without conflicts, verify wrapper binding, select SANDLINE and test visually. GitHub HEAD not independently verified; no push.

---

# SwirlDesk 1.4.0-test.1 — SANDLINE Core

2026-12-09 · TEST, not production-approved. Base: supplied 1.3.1 archive, commit comment a21316f4fe1234d96e58ffd93b934ca20924abdb; original source doctor 530/530. Current remote HEAD could not be independently retrieved.

Fifth selectable desktop theme: `swirldesk-sandline`. Own 21-line, three-color text dune Fastfetch logo and real Fastfetch modules, Kitty, native Fuzzel, Waybar, Hyprland decorations, Dunst, GTK3/4 CSS, small icon overlay, Hyprlock, and original procedural landscape wallpaper. Use Super+Shift+T. Existing active theme remains selected on upgrade; normal session startup and monitor configuration remain unchanged. No new package, root action, service or dependency introduced. SANDLINE uses existing generic Control Center. Existing greeter untouched: AUTO currently falls back to FIELD for SANDLINE; fixed palette remains unchanged. Qt, notes, desktop widgets and dedicated login palette are later phases. No actual graphical session validation; Fastfetch installed-version compatibility needs live test.

Fastfetch dispatch: `swirlfetch` and managed `~/.config/fastfetch/config.jsonc` link switch with theme; private standalone file or external link preserved. Nerd Font icons require existing font; fallback: `fastfetch --config ~/.config/swirldesk/themes/swirldesk-sandline/fastfetch/plain.jsonc`. New Kitty windows and newly started GTK apps are the intended first validation. No autostart windows.

Upgrade: separate extracted source, normal user, `./bin/swirldesk-doctor --source`, `./install.sh --upgrade --no-packages --dry-run`, then only if no conflict `./install.sh --upgrade --no-packages`. Keep prior archive and private backup. Switch back to previous theme via Super+Shift+T if appearance is wrong. Do not copy over installed tree or force conflicts.

---

# 1.3.1 — publication preparation (2026-12-06)

- Promote the owner-tested 1.3.1 TEST runtime without code changes.
- Refresh current release, installation, handoff and validation documentation; no Plasma installation instructions apply.
- Prepare cumulative Git update from the confirmed 1.1.2 publication. Remote push remains a separate owner action.

---

# 1.3.1 TEST

- Central bounded logout for four themes and Super+Shift+E.
- Portal startup stop/reset/start recovery and diagnostics.
- Mocked lifecycle tests, no changes to graphical styling, monitors, or greeter.

---

# 1.3.0 TEST

Remove Plasma tree and dedicated entry points; remove --plasma option; retirement migration and backup. Session portal initialization, Dunst busctl check/lock FD fix, independent MATRIX effect kick. No changes to theme assets, Greetd or monitor manager.

---

# 1.2.0 TEST

Added optional GREET palettes, AUTO/fixed selection, shared menu in all Hyprland Control Centers, nonprivileged theme synchronization and explicit reversible system migration. 1.1.3 HF1 accepted. No changes to monitors, Waybar designs, wallpaper defaults or PAM.

# 1.1.3 TEST HF1 — Nord wallpaper correction

Correct DEBIAN/GRAPHITE default to `wallpapers/WaveWNord/wave-Dark-nord-debian.jpg` (Nord variant). Supersedes earlier 1.1.3 TEST archive; no other runtime changes.

# 1.1.3 TEST — theme correction (2026-12-06)

- Add missing GRAPHITE cursor configuration (Adwaita, consistent with GTK); remove legacy pseudotile and misc:vfr options.
- DEBIAN and GRAPHITE default to wallpapers/WaveWNord/wave-Dark-nord-debian.jpg; restore defaults when cached path is missing or invalid, preserve valid custom wallpaper on reload. Explicit theme selection reapplies the theme default.
- Keep existing per-theme Waybar CSS and configs, monitor manager, FIELD/MATRIX visual profiles, Plasma and greetd unchanged.

# 1.1.2 — publication preparation (2026-12-06)

- Promote 1.1.2 TEST unchanged in runtime behavior following user confirmation. Refresh documentation and manifest only.
- Record transient, non-reproducible slow MATRIX login; no speculative startup changes.
- Greetd theme support planned separately.

# 1.1.2 TEST — 2026-12-06

- Monitor watcher 0.4: recover from transient monitor/IPC errors with delay; reconnect to the same compositor instance for up to 30 seconds; retain dock allocation in memory.
- Rotating diagnostic log under ~/.local/state/swirldesk/monitor-manager.log.
- Independent bounded wallpaper and Waybar retries; startup ensures a Waybar process, genuine hotplug restarts once then ensures on retry; normal reload does not restart.
- Waybar start waits two seconds for child survival and retries failed starts up to three times per helper call. No forced kill, no graphical readiness guarantee.

# 1.1.1 TEST — 2026-12-06

- Remove FIELD per-monitor persistent workspace buttons, matching other Hyprland themes.
- Central serialized Waybar stop/wait/start, session scoped, no SIGUSR2 or forced kill; only restart after actual managed topology change, not ordinary configuration reload. Startup ensures one process; explicit UI/theme actions restart.
- Installer accepts a manually applied semantically identical FIELD fix (including whitespace differences); other local edits still conflict.

# 1.1.0 TEST — 2026-12-06

- Integrated native dock/mobile monitor manager, removal of competing xfsettingsd startup and lid-based layouts, existing visual restore, reserved workspace rules.
- Installer migrates known affected includes and retires known obsolete files with backup; unknown edits stop or remain inactive (retired only). Hardware profile stays outside source. Display entry no longer launches nwg-displays.
- Source manifest reconciled with uploaded Git baseline (including canonical FIELD symlinks). No theme assets changed. Composer path in default zsh config generalized; installed local shell/package list preserved.

# Changelog

## 1.0.0 — 2026-11-28
- RC2 dry-run and live upgrade confirmed by user without conflicts. Promote RC2 as final consolidated source baseline.
- Add read-only global `swirldesk-doctor` inventory, release/manifest tooling and detailed handoff, installation, development and validation documentation.
- No changes to the RC2 installer logic, theme files, effects, Plasma implementation or keybindings.
- Fresh real Debian/APT installation and bundled Plasma activation still require live verification.

## 1.0.0-rc2 — 2026-11-28
- Preserve the local regular package list on upgrade; the release package list remains the source for optional dependency installation.
- Recognize 24 explicitly mapped historical FIELD SVG aliases only when the relative symlink resolves to the expected internal canonical regular file and its SHA-256 equals the release SVG. Preserve verified aliases without replacing them. Other conflicts still abort.
- No changes to theme assets or running sessions.

## 1.0.0-rc1 — 2026-11-28
- Consolidated original SwirlDesk and all MATRIX releases through 0.9.1 plus FIELD Plasma 0.9.3.7.
- Added master installer with fresh/upgrade/dry-run, historical fingerprint checks, conflict protection, timestamped file backup and separate optional KDE packages.
- Added portable monitor defaults, sanitized example VM config, portable home paths, Git ignore rules and master handoff.
- No change to integrated MATRIX visuals, effect controls, or FIELD shortcut/QML implementation. Historical changelogs remain at `matrix-support/CHANGELOG.md`, `FIELD-CHANGELOG.md` and `FIELD-PLASMA-CHANGELOG.md`.


## 1.4.0-test.4 — 2026-12-09
Supersedes flawed TEST 3; based on exact TEST 2, not reconstructed 1.3.1. Preserve SSC wrapper, SANDLINE wallpaper/lock/Fastfetch and monitor profiles. Fastfetch hex colors replaced by equivalent ANSI RGB. All five themes synchronize icon selection; new Debian/Graphite place/device overlays; existing FIELD/MATRIX retained. Greetd SANDLINE is optional and separately installed via greet-theme-install.sh check/install; no PAM/config/session/service change. Existing fixed mode retained. TEST 3 is not a supported upgrade baseline; conflicts must stop. No graphical or real greetd validation.


## 1.4.0-test.5 (2026-12-09)
TEST 4 user-confirmed 8/8 core checks. Exact TEST 4 baseline; native SANDLINE Control Center added with read-only telemetry and delegated actions, theme-scoped window rule and three GSettings dependencies. No SSC, monitor logic, greetd or existing theme asset changes. See SANDLINE.md and VALIDATION.md. Graphical live test pending; no GitHub push. Next: live test control center and then Qt/cursor/prompt.


## 1.4.0-test.6-HF2 — 2026-12-09
User confirmed TEST 4 (8/8) and TEST 5 (10/10) live checks; TEST 6 manual cursor alias fixed the cursor after relogin/pointer update, not an explicit HF1 live acceptance. User reports white Firefox system theme and blue context menus and requested all five Firefox palettes. Exact verified HF1 baseline; no remote HEAD available. New optional `swirl-firefox` profile-specific symlink (explicit opt-in only) loads the active theme's local UI stylesheet on Firefox restart. No prefs.js/user.js/policy/SSC changes, no automatic browser process actions, no extension or signing changes. Existing CSS and foreign links refused. GTK per-theme environment include follows general defaults; GSettings GTK theme and dark appearance sync on selection/login. DEBIAN/GRAPHITE add menu/selection GTK CSS; local environment file kept but GTK_THEME superseded by active theme. See FIREFOX.md for activation, undo, sandbox and Firefox-version caveats. Live Firefox/GTK tests, Qt tests and full regression still open; next TEST 7 system monitor after live acceptance.


## 1.4.0-test.7 — SANDLINE System Monitor

Baseline: exact SHA256-verified 1.4.0-test.6-HF3 archive. The maintainer reported Firefox now fits (positive live feedback, not separate validation of every theme or SSC security property). PNG Fastfetch and wallpaper retained. Qt live check remains open. GitHub URL could not be opened; no remote HEAD verification or push.

New native GTK3/Cairo on-demand system monitor (`swirl-system`): CPU counter deltas, RAM MemAvailable, physical network RX/TX byte counter deltas, root filesystem usage, selected CPU hwmon/thermal sensor, battery/AC and uptime. 60 bounded samples at approximately one second, graphs reset on reopening, gap for missing data, network graph auto-scales. No logging of telemetry, network calls, background service or autostart. GTK application ID enables single instance in a normal D-Bus session; closing/Escape or switching away from SANDLINE ends the application. Movable floating window, no workspace pinning. SANDLINE Waybar CPU/RAM/disk left-click opens it; right-click retains btop. Overview of native Control Center adds a separate launcher and retains btop. Existing package core already includes GTK3 and python3-gi-cairo; on no-packages upgrades install missing packages manually if needed. Other themes, monitor config, session, greeter, SSC and Firefox unchanged. No writes to /proc or /sys. Network totals include physical interfaces only, no tunnel/bridge double-counting; unsupported sensors show N/A. No CPU/GPU process management. Next: live test system monitor, then TEST 8 music widget.


## 1.4.0-test.8 — SANDLINE Music

Added native SANDLINE Music controller, MPRIS auto/manual selection, metadata, transport, seek, shuffle/repeat, player volume, local cover and opt-in TIDAL cover, Waybar and Control Center integration. No other-theme changes or new dependencies. TEST 7 live feedback recorded.

## 1.4.0-test.9 — SANDLINE Notes & Tasks (2026-12-09)

TEST 8 user-confirmed 13/13 live checks with SONE. TEST 9 uses the exact SHA256-verified TEST 8 archive; remote GitHub HEAD unavailable, no push. New on-demand GTK3 notes/tasks editor via `swirl-notes`, SANDLINE Waybar and Control Center; floating window, local SQLite v1 outside managed config, autosave, categories/search, pinned entries, task completion, Markdown source and non-overwriting export. No new package, network, sync or background service. Other four themes, SONE controller, system monitor, Fastfetch artwork, wallpaper, SSC and Firefox untouched. See SANDLINE_NOTES.md. Next: TEST 9 live check, then RC regression, including Qt and all five themes.

## 1.4.0-test.9-HF1 — Notes view-switch fix (2026-12-09)

User reported that clicking Aufgaben returned to Notizen in TEST 9. Native GTK3 signal test reproduced `Gtk.ToggleButton.set_active()` emitting `clicked`, causing recursive view changes in the original handler. The two view selectors are now ordinary GTK buttons with an explicit `view-active` CSS class, driven by `kind`; switching saves pending edits first, failed saves retain the existing view, and clicking the already active view is a no-op. No database schema, data path, widget launcher, theme, package or security changes. Exact SHA256-verified TEST 9 archive is the baseline. Five new view tests (including actual GTK3 button signals via ctypes/Xvfb) and twelve existing notes tests passed. Full PyGObject application UI is not tested here; user live check required before RC. No remote HEAD verification or push for this isolated hotfix.

HF1 upgrade validation: exact TEST 9 dry-run, upgrade and repeat as unprivileged user passed; existing SQLite note and completed task byte-identical, SSC keybind, private config and art retained. Source doctor 739/739.

## 1.4.0-test.9-HF2 — Notes checkbox colors (2026-12-09)

The maintainer confirmed HF1 view switching works and reported blue task checkboxes. Exact SHA256-verified HF1 archive used. Notes application CSS now explicitly styles the GTK3 `checkbutton check` node: coyote border for unchecked, sand fill and dark native check mark for checked, hover/focus and muted disabled states, plus indeterminate state. Scope is `.sand-notes` only (including Anheften, Erledigt and Erledigte ausblenden); no global GTK palette, data/schema, installer logic, dependencies or other widget changes. Native GTK3 CSS parsing and pixel checks passed under Xvfb with Adwaita and Adwaita-dark for unchecked, checked and disabled states. 12 SQLite/export and 5 view-switch tests passed. Full PyGObject application and actual Hyprland display remain untested; hover/focus not independently rendered. No remote HEAD check or push for this isolated change. Next: user confirms colors, then RC1 and outstanding full regression/Qt live checks.

HF2 upgrade verification: exact HF1 dry-run, upgrade and repeat as nobody passed; SQLite database byte-identical; SSC, private config, other themes and art retained. Source doctor 741/741.
