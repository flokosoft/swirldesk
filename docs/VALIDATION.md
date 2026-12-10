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

The maintainer reported all RC1 live checks passing, published 1.4.0, and later reported that the Notes button between Music and CPU could not be clicked. Exact SHA256-verified final publication archive used; remote HEAD has not been independently checked. Notes moves to the left after workspaces; Music remains right. Both use labelled, padded, bordered buttons with hover contrast, CPU gets a small left inset. Center title limited to 22 characters and `fixed-center: false` to favor flexible layout. `SUPER + N` opens Notes only with SANDLINE active; no packaged binding conflict found; local external bindings must be checked. `SUPER + SHIFT + N` remains display-name setup. Shortcut help and tooltip updated. No edits to shared keybinds, installer, database, player code, other theme files, Firefox/SSC, monitors or dependencies. Actual Waybar click allocation and Hyprland runtime not reproduced; live acceptance on dock/mobile monitors required. This is a maintenance preview, not a new public tag.

## 1.4.0 — release preparation (2026-12-09)

Base: verified RC1 archive SHA256 `cdd3e0b9fdac7eb5ec0984393d3e16ce1e009458e16564b80aead20f78a8c442`. Maintainer reported 21/21 successful live acceptance checks (including Qt5/Qt6, all five themes, monitor dock/mobile, SSC Firefox, all three widgets, login and lock). This is user-reported, not an independently witnessed system run. No runtime, package-list, artwork or installer changes; only version, public-facing documentation and regenerated manifest. Historical first-name references generalized for publication. Feature freeze continues. Prepared source is not published or cleared for redistribution; no project LICENSE in supplied archive, historical assets need provenance and permission review, current GitHub HEAD not independently retrievable. Pristine Debian APT and independent resource benchmarks remain unverified. See PUBLICATION.md and ASSET_REVIEW.md. Original 1.3.1 Git archive identifies commit `a21316f4fe1234d96e58ffd93b934ca20924abdb`; reconcile remote via SSH before importing. No force push or history rewrite. All earlier entries are historical.

## 1.4.0-rc.1 — feature freeze / quality assurance (2026-12-09)

Exact SHA256-verified TEST 9-HF2 archive; user confirmed the Notes color fix. SANDLINE general GTK3/GTK4 accent controls and music checkbox styled, complete-theme-only menu, include-safe installer ordering. No new functionality, dependencies, data schema, other four theme assets, artwork, Firefox/SSC, greeter or monitor rule changes. See [RC1 audit](RC1_AUDIT.md) for current test results, limitations and live acceptance. Prior entries describe historical releases; do not treat old next-step notes as current. Final release is blocked on live acceptance, Qt/fresh APT checks or explicit scope decisions, and publication review. Remote HEAD unavailable; no push.

## 1.4.0-test.6-HF3 — Firefox local copy and tab contrast (2026-12-09)

Exact SHA256-verified HF2-PNG2 baseline. User approved PNG Fastfetch and wallpaper; Firefox local CSS test made menus appropriate after manual dark appearance, with poor active-tab contrast. User subsequently approved the manual CSS fine-tuning. All five browser palettes now have explicit readable selected/visuallyselected tabs, accent line and muted inactive labels; SANDLINE adopts warm graphite browser chrome. Firefox's own dark appearance preference remains manual; webpage colors (including ChatGPT) are not controlled. No changes to SSC, Firefox security preferences, user.js, prefs.js, browser policies, Firefox process lifecycle, PNG assets, monitor rules or greeter.

New local-copy CLI: `swirl-firefox enable PROFILE` creates an owned profile-local CSS or migrates the exact HF2 symlink; `adopt PROFILE` explicitly backs up an existing regular private CSS before replacing it; `status PROFILE` checks registration and content checksum; `sync` refreshes explicitly registered, unchanged copies from the selected theme at theme selection/login; `disable PROFILE` removes only recognized CSS, leaves backups for manual restoration. Registry under SwirlDesk state, never shipped; no profile scan, no automatic conversion of private CSS. No additional packages. See FIREFOX.md. User must close Firefox before enable/adopt/disable, retain the enabled custom stylesheet preference, and restart after theme changes. Existing manual dark setting remains intact. GitHub HEAD unavailable; no push. Next: live test Firefox ESR + SSC, all-theme changes and re-login; then TEST 7 system monitor. Qt and full regression still open. Historical statements below describe earlier releases, not current behavior.

Validation performed for HF3: 13/13 Firefox/GTK tests, 7/7 PNG Fastfetch, 7/7 session lifecycle, 15/15 monitor, 12/12 Waybar (54 total); exact PNG2 dry-run, upgrade and repeat as unprivileged user, explicit adopt and backup, SSC binding and private environment/monitor/profile files preserved, PNG and wallpaper byte-identical; five CSS files parsed with tinycss2, modified shell scripts pass bash -n. Actual ESR/SSC rendering, full desktop regression, Qt and real login are not tested here.

## 1.4.0-test.6-HF2-PNG1 — SANDLINE PNG visual test

Focused build from exact verified HF2. Approved desert artwork is a local transparent PNG, with real Fastfetch data and automatic `swirlfetch` image selection in local Kitty. All text configurations remain unchanged, and non-Kitty/explicit calls fall back to text. See `docs/SANDLINE_PNG.md`. Seven targeted tests and exact HF2 dry-run/upgrade/repeat passed; SSC keybind, private environment and Firefox CSS preserved. Visual live test pending. Firefox HF3 remains open, no SSC or Firefox-profile changes. No new dependencies or remote push.

## 2026-12-09 — TEST 6

## 1.4.0-test.6-HF1 — 2026-12-09

The maintainer reported TEST 6 SANDLINE cursor falling back to Hyprland's blue cursor. Adwaita worked; the installed local-share symlink and XCursor file were present. The additional `~/.icons/SwirlDesk-Sandline-Cursors` symlink to the existing local-share link fixed the cursor. User confirmed it also appeared after logging in again and moving over Waybar. This is user live feedback for the manual fix, not a live test of HF1 or of all TEST 6 features.

HF1 uses the exact SHA256-verified TEST 6 source. Installer and registration helper now support both icon locations, preserving equivalent chained aliases and private conflicting files. Both destinations are checked by the runtime helper before creating either link. The managed Hyprland configuration loads the theme cursor after common environment defaults; local environment.conf, monitor rules, SSC keybind and all cursor assets remain unchanged. Existing login initialization is retained and failures logged in startup.log. No native Hyprcursor, additional packages, greeter changes, or system configuration changes. Other themes retain their declared cursor assets; all-theme runtime switching and new-app environment propagation still need live testing. Existing sessions may retain cached pointer surfaces until a client requests a new cursor; relogin is recommended. Customized main Hyprland includes remain protected by the installer conflict guard.

Validation: six isolated cursor hotfix tests and seven session lifecycle tests passed. Exact TEST 6 dry-run, upgrade and repeat passed as nobody both with and without the manual alias, retaining private environment, monitor rule and SSC wrapper. Source integrity checked. Graphical Hyprland/GTK/Qt and full regression suite not run for HF1. GitHub HEAD unavailable (DNS failure); no push. Next: confirm HF1 and cursor across all themes, then TEST 7 system monitor. Qt live tests remain open unless separately confirmed.

Exact TEST 5 archive checksum and 630/630 source doctor passed. Test 5 live feedback: 10/10 user-reported checks; TEST 4: 8/8. TEST 6 test_sandline_design 18/18 (including libXcursor loading each binary/alias at 24/32/48, structural assets, mock UI theme switch, Qt opt-in and private prompt), test_sandline 13/13, control 6/6, monitor 15/15, Waybar 12/12, session 7/7, greet 6 passed/1 skipped (77 passed, 1 skipped across completed suites). Icon regression timed out; no full-suite pass claimed. Actual TEST 5 fresh simulation, dry-run, upgrade, repeat and unknown-conflict test passed as nobody in disposable HOME; retained SSC wrapper, local windowrules and dock, active theme and private prompt. Qt/Starship executables and graphical Hyprland runtime not tested. No GitHub push; remote inaccessible. Existing theme data unchanged outside SANDLINE; shared switcher, installer, login cursor hook changed.

# 1.4.0-test.2 validation (2026-12-09)

- Unprivileged disposable-HOME 1.3.1 fresh install and upgrade to test.2: PASS. Exact SSC wrapper binding preserved in dry-run, upgrade and repeat; active Hyprland include readback matches. Arbitrary alternate browser and extra unknown edits still conflict. Local monitor profile/cache retained.
- Existing monitor upgrade fresh/repeat suite: PASS, including unknown keybinds and separate include rejection.
- Original theme assets and canonical keybinds unchanged. No live desktop or SSC wrapper execution tested. test.1 historical tests below are not newly repeated.

---

# 1.4.0-test.1 SANDLINE validation (2026-12-09)

- Input source doctor: 530 managed files, all matched.
- 13 unittest cases via master/test_sandline.py (including inherited theme tests): PASS, mocked commands in disposable HOME.
- Exact 1.3.1 fresh install in disposable HOME then upgrade to 1.4.0-test.1, conflict guard, local profile/cache preservation, repeated upgrade: PASS as unprivileged nobody, no package operations.
- Monitor regression 15/15, Waybar 12/12, session lifecycle 7/7, greeter 7/7: PASS unprivileged.
- Changed Bash syntax, Python AST and JSON parse: PASS. No actual Hyprland, GTK, Fastfetch, Fuzzel, Waybar or Hyprlock graphical execution; Fastfetch binary unavailable in build environment. Real lock/unlock and dock transitions remain required. No claim of production approval.
- The original four theme directories, shared compositor configuration and monitor manager remain byte-identical to the input manifest. Existing root greeter remains unchanged. This is a core theme test, not the complete dashboard/Qt/Notes/login theme milestone.

---

# 1.3.1 publication validation (2026-12-06)

- Owner log: ordered logout and portal stop at 17:16:55; next-session initialization and Settings ready both at 17:17:03. Owner subsequently reported all well and requested release. No claim of exact visual completion time or separately confirmed complete reboot/all-theme/OS cleanup checks.
- Re-ran 7 lifecycle, 15 monitor, 12 Waybar, 5 theme, 7 greeter and 28 MATRIX component tests unprivileged: 74 passed. Additional telemetry and visual checks: 8 passed. Historical overlay suites: 6 passed, 3 failed (test_enable_idempotent_rollback, test_dispatch_and_rollback, test_fallback_confirm_cancel); the same three failures were reproduced with the same test commands on 1.1.2. No runtime change or attempt to repair unsupported historical overlays.
- Direct 1.1.2 fresh fixture -> 1.3.1 dry-run, upgrade and repeat upgrade succeeded in an unprivileged disposable HOME with no APT calls; personal monitor JSON/conf retained byte-for-byte, retired Plasma file removed and new logout binding present.
- Release archive SHA-256 verified before promotion. Remote repository could not be contacted; reconstructed 1.1.2 tree from original Git archive and previously applied release patch. Current runtime retained without changes.

---

# 1.3.1 TEST

Mock lifecycle tests: 7 passed; monitor 15, Waybar 12, theme defaults 5, Greetd 7 (unprivileged), MATRIX regressions 28 passed. 1.3.0 fresh disposable HOME then 1.3.1 dry-run/upgrade passed, retaining local dock profile and migrating keybind; changed Bash/Python syntax checked. Real logout, visual startup, portal behavior and all themes still require local verification. See SESSION_LIFECYCLE.md.

---

# 1.3.0 TEST

1.3.0: see HYPRLAND_ONLY.md. Tests executed: 1.2.0 archive SHA-256 verified; isolated fresh and exact 1.2.0 upgrade, verified retired aliases and backups, modified retired-file and monitor profile retention, repeated upgrade; legacy RC2 protected-configuration and alias test; mocked portal call order and failure path; 15 monitor, 12 Waybar, 5 theme, 7 GREET (non-root), and 28 MATRIX tests passed. Python AST (55 files) and shell syntax (123 scripts) passed. Tests are isolated or mocked, not a live graphical session or real APT removal. Dunst ownership fallback has syntax coverage but has not been exercised on an actual session bus.

---

# 1.2.0 TEST validation

- 7 GREET unit tests (unprivileged), 5 theme tests, 15 monitor tests, 12 Waybar tests passed in simulated environment.
- Unprivileged disposable-HOME fresh HF1 install, upgrade dry-run, upgrade to 1.2.0 and repeated upgrade passed; local monitor JSON and wallpaper cache byte-preserved. `master/test_greet_upgrade.py /path/to/1.1.3-hf1` reproduces. Monitor manager, Waybar helper/designs, wallpaper restore/defaults, existing greetd config and legacy session/launcher source byte-identical to HF1. Changed shell/Python syntax checked.
- System greeter installation, actual tuigreet rendering, login and restore on Debian remain open. No system files changed by tests.

# 1.1.3 TEST HF1 validation

- All five theme-default tests rerun successfully with the corrected Nord path and stubbed graphical commands.
- Unprivileged disposable-HOME fresh installation of original 1.1.3 followed by conflict test, dry-run, upgrade and repeat upgrade to HF1 passed (adapted existing upgrade fixture); local profile and wallpaper cache preserved. Actual graphical validation pending. Other regression results below refer to the unchanged prior TEST stand.

# 1.1.3 TEST — theme correction validation (2026-12-06)

- Five theme-switch/restore tests passed using real scripts with desktop commands stubbed; GRAPHITE core, DEBIAN/GRAPHITE wallpaper, custom cache preservation and per-theme Waybar config/CSS link targets checked.
- Unprivileged disposable-HOME fresh installation of exact 1.1.2 source, conflict rejection, dry-run, upgrade and repeat upgrade passed; local dock JSON/conf and wallpaper cache unchanged. No apt calls.
- 15 monitor, 12 Waybar and 28 MATRIX regression tests passed; 56 managed Python files AST parsed, 156 managed shell files Bash syntax checked.
- Source manifest refreshed retaining historical signatures. Existing Waybar designs and monitor manager remain byte-identical to 1.1.2. No new greeter or Plasma changes. Graphical theme activation, cursor rendering, wallpaper/Waybar appearance and hotplug are not tested in this environment. User confirmed 1.1.2 push; remote state could not be independently retrieved.

# 1.1.2 — publication validation (2026-12-06)

User reported successful installed 1.1.2 operation; transient MATRIX login delay no longer reproducible, including after reboot. User requested publication. This does not certify every graphical test, fresh Debian/APT installation or Plasma activation. Runtime source unchanged from 1.1.2 TEST.

# 1.1.2 TEST validation — 2026-12-06

- 15 monitor unit tests, 12 Waybar unit tests and 28 MATRIX regression tests passed (mocked compositor/process interactions, not graphical).
- Exact 1.1.1 fresh fixture and upgrade as unprivileged user in disposable HOME passed; local profiles preserved, unexpected managed edit blocked, repeated upgrade succeeds. No apt calls.
- 54 managed Python files AST parsed, 156 managed .sh files Bash syntax checked. Source manifest doctor: 828 matching, 0 issues.
- No real compositor or Waybar process test in this release; original exit not reproduced. User manual 0.3 log confirms transitions only, not visible Waybar readiness.

# Master RC validation

- Replayed all supplied release archives in chronological order in two isolated trees; all guarded integration steps succeeded.
- Five integrated component-manager integrity checks (digital, rain, CRT, digital session, settings) and MATRIX icon inventory passed.
- 28 existing tests passed: 5 rain, 6 CRT, 9 digital session, 8 settings.
- Three ES 3.00 shaders compiled and linked using Mesa/EGL.
- As an unprivileged user in isolated homes: dry-run, fresh source installation, repeat upgrade and upgrade from the replayed full 0.9.1 chain succeeded with --no-packages. The new bin link, icon link, active theme and doctor checks were verified. A changed monitor profile, active MATRIX theme, saved CRT preference and previous development backups survived upgrade. Unknown customized theme switcher triggered the conflict guard, leaving it unchanged.
- Package installation via apt, optional backports and Plasma package installation are not exercised in this container; the installer does not claim a tested fresh Debian desktop. No real power commands or graphical session changes were made.
- Historical per-overlay tests are retained, but not all intermediate-version fixtures are expected to pass against the consolidated tree. Real desktop validation is still required.

## RC2 installer regression
See master/test_rc2.py for the isolated alias and package-list regression test; real ThinkPad upgrade subsequently confirmed successful by user.

## Final release — 2026-11-28

User confirmed RC2 dry-run returned no conflicts and the actual upgrade completed. Earlier development live feedback is recorded in component history; no exhaustive graphical check is inferred. 1.0.0 changes only documentation, VERSION, manifest and added inventory/release tooling; the RC2 installer logic and theme files are unchanged. Newly executed release checks are recorded below. Real fresh Debian/APT, full new Plasma activation, and final 1.0.0 live upgrade remain pending.

New checks actually run for 1.0.0:

- Verified SHA256 of both RC2 archives; compared final managed signatures to RC2. Only seven existing files changed (VERSION, README, five project documents), six files added (doctor wrapper, doctor, manifest updater, three documentation files). `master/install.py` byte-identical to RC2. All theme/effect/Plasma/shared configuration files unchanged.
- 28/28 MATRIX regression test methods passed again (rain 5, CRT 6, digital session 9, settings 8). 47 Python files parsed with AST and 169 Bash scripts syntax-checked.
- `master/test_rc2.py` passed unprivileged with disposable HOME: fresh --no-packages, 24 known aliases, local package list and keybinds, upgrade, canonical modification, external and broken link rejection.
- Actual RC2 source installed into another disposable unprivileged HOME, then final 1.0.0 dry-run and upgrade; retained 24 verified aliases, local package list/keybinds, active MATRIX and saved CRT/Rain preferences. New installed doctor reported 797 matching / 26 local retained / 0 issues; repeated upgrade succeeded. Unexpected theme-switcher modification was reported by doctor without modifying the file.
- Release archives retain Unix symlinks and permissions. Source manifest inventory and tar/ZIP parity are checked at packaging; checksums are distributed separately. Earlier Mesa/EGL shader tests were not repeated because all three shader files are unchanged.

No new GUI, actual package install, power command, compositor or remote GitHub action executed. The final package itself still requires the user's live upgrade check.

## 1.1.0 TEST — 2026-12-06

Local v0.2 integration received positive user feedback. This is not a live test of the new master installer. Source baseline: uploaded Git commit d8f9c92e8a70fe61d76f7a968e0cefefa3a327e1. Reconciled the original 30 inventory discrepancies: 24 historical FIELD aliases (Git symlink representation), six other source/config entries as reported by original doctor (including old profiles); known historical signatures retained. The final package intentionally excludes fonts, runtime state and pycache. No GUI, real APT, live power actions, or GitHub push in build environment.

New checks actually executed for 1.1.0 TEST:

- 10/10 monitor unit tests with mocked IPC, including v0.2 defaults, custom geometry, unknown topology, stable hardware identity, workspace plan, ignored monitor command and external mismatch.
- Disposable unprivileged HOME: master RC2 regression (24 aliases, local package list and other protected configuration, canonical modification and unsafe link rejection); fresh + repeat upgrade; actual uploaded baseline upgrade; baseline plus exact supplied v0.2 integration patch/manager with modified retired profiles. Local dock files retained byte-for-byte; unknown protected edits and separate local include cause preflight rejection; obsolete known files removed and modified retired files retained. No packages installed.
- Existing MATRIX regression suites passed: rain 5, CRT 6, digital session 9, settings 8 (28 total). 50 Python files AST parsed, 168 Bash scripts syntax checked. Source manifest inventory validated. These are non-graphical checks only.
- Not tested here: real Hyprland runtime for final package, all four theme appearances, GTK/XSettings, Waybar, lid/suspend, Plasma, real Debian/APT, new geometry on another machine. The v0.2 user's positive report is prior evidence, not release-wide validation.

## 1.1.1 TEST — 2026-12-06

- User reported FIELD workspace growth and duplicate Waybar after manual SIGUSR2; manually removing persistent workspace placeholders and terminating/restarting Waybar resolved the reported symptoms. No assertion that Hyprland created extra workspaces; no compositor workspace deletion.
- 10 new Waybar/hotplug helper and FIELD configuration tests; 10 existing monitor tests; 28 MATRIX tests (5 rain, 6 CRT, 9 digital session, 8 settings) passed. 53 Python files parsed, 156 `.sh` scripts syntax-checked.
- Real Linux process-control smoke test with a dummy executable named waybar: ensure, restart, simultaneous helper calls serialized, one process at end, other display process untouched. No real GUI process was started in build environment.
- Unprivileged disposable-HOME fresh/repeat, RC2 alias/protection regression, and upgrade from exact 1.1.0 archive with differently formatted manual FIELD correction: passed. Unknown FIELD edits blocked, private JSON/conf retained byte-for-byte.
- 1.1.1 live graphical behavior, all themes, repeated docking, actual Waybar version/process readiness and GTK/lock/suspend still require testing. A successful process start is not proof of correct rendering. No real apt or GitHub push.


## 1.4.0-test.4 — 2026-12-09
Supersedes flawed TEST 3; based on exact TEST 2, not reconstructed 1.3.1. Preserve SSC wrapper, SANDLINE wallpaper/lock/Fastfetch and monitor profiles. Fastfetch hex colors replaced by equivalent ANSI RGB. All five themes synchronize icon selection; new Debian/Graphite place/device overlays; existing FIELD/MATRIX retained. Greetd SANDLINE is optional and separately installed via greet-theme-install.sh check/install; no PAM/config/session/service change. Existing fixed mode retained. TEST 3 is not a supported upgrade baseline; conflicts must stop. No graphical or real greetd validation.

TEST 4 verified 2026-12-09: source doctor 625/625 before adding portable upgrade test; 7/7 greet wrapper/preference tests as nobody; 3/3 targeted icon/ANSI configuration tests; unprivileged 1.3.1 upgrade with SSC override and unknown-change rejection, exact TEST 2 upgrade and repeat with SSC override and all five icon directories/lockscreen check. Existing sandbox test run for complete inherited icon suite timed out, so no complete suite claim. No Fastfetch executable installed in container, no graphical Hyprland session and no real privileged greetd installation. The RGB syntax is verified against documented ANSI syntax, not the user's installed version. Greetd tests mock setvtrgb/tuigreet. Do not reboot until optional greeter installer check and install succeed; no service restart. TEST 3 must be skipped.

## TEST 5 validation
- TEST 4 SHA256 verified; source doctor 626/626.
- Six control tests passed (CPU, RAM, monitors, missing queries, dispatch five themes, missing GTK fallback).
- GTK rendering unavailable (gi missing); no graphical or system-level validation.
- Exact TEST 4 archive -> TEST 5 in isolated unprivileged HOME: dry-run, upgrade and repeat upgrade passed. SSC wrapper, local window rules, dock config and active theme preserved; unknown keybind edit blocked.
- Monitor tests 15/15, Waybar 12/12, session lifecycle 7/7 passed (mocked). Inherited complete icon suite timed out; no full-suite pass claimed. Actual GUI, real APT and Hyprland runtime remain pending.


## 1.4.0-test.6-HF2 — 2026-12-09
User confirmed TEST 4 (8/8) and TEST 5 (10/10) live checks; TEST 6 manual cursor alias fixed the cursor after relogin/pointer update, not an explicit HF1 live acceptance. User reports white Firefox system theme and blue context menus and requested all five Firefox palettes. Exact verified HF1 baseline; no remote HEAD available. New optional `swirl-firefox` profile-specific symlink (explicit opt-in only) loads the active theme's local UI stylesheet on Firefox restart. No prefs.js/user.js/policy/SSC changes, no automatic browser process actions, no extension or signing changes. Existing CSS and foreign links refused. GTK per-theme environment include follows general defaults; GSettings GTK theme and dark appearance sync on selection/login. DEBIAN/GRAPHITE add menu/selection GTK CSS; local environment file kept but GTK_THEME superseded by active theme. See FIREFOX.md for activation, undo, sandbox and Firefox-version caveats. Live Firefox/GTK tests, Qt tests and full regression still open; next TEST 7 system monitor after live acceptance.

HF2 executed validation: 8/8 profile/GTK/scope tests (unprivileged), 6/6 cursor, 7/7 session, 5/5 actual theme-switch/default tests with mocked desktop, 15/15 monitor, 12/12 Waybar = 53 passed. Exact HF1 dry-run, upgrade and repeat as nobody with untouched private Firefox CSS/user.js/prefs.js, SSC binding, environment and monitor configuration. Five Firefox stylesheets parsed with tinycss2 (syntactic validation, not Gecko rendering). Bash syntax/Python AST passed. No Firefox executable, real compositor or SSC environment available; full regression not run. Github DNS resolution failed, no push. Source doctor 718/718 before final documentation refresh.

## PNG2 wallpaper validation (2026-12-09)
- Source PNG1 SHA256 verified; new JPEG decoded as 2560x1440 RGB from original 1672x941 image, Lanczos resampling.
- Seven Fastfetch PNG tests and five theme-default tests passed. Exact PNG1 fresh install, dry-run, upgrade and repeat under isolated unprivileged HOME passed; verified old managed wallpaper backup, existing personal wallpaper copy, private Firefox CSS, SSC binding, wallpaper state and Fastfetch PNG preservation.
- No real swaybg, Hyprlock or desktop run; current remote HEAD not checked for this focused asset-only update. No full regression run.

## TEST 7 — SANDLINE System Monitor

Exact HF3 input SHA256 verified. 71 automated tests passed: new monitor 11 (including local Linux JSON sample), Control Center 6, Waybar 12, monitor management 15, session lifecycle 7, Fastfetch PNG 7, Firefox 13 (unprivileged; root intentionally refused, initial root run not counted). Exact HF3 fresh baseline, dry-run, upgrade and repeat under nobody passed; byte comparisons covered private Firefox files, SSC binding, private environment/monitor rule, both artwork files, all files in four other theme directories and new launcher. Source doctor 727 matching. Bash syntax and Python AST checked; archive integrity checked. GUI GTK/Cairo unavailable here; no actual Hyprland, D-Bus singleton, sensor coverage on ThinkPad, real Waybar click or window rules tested. Full regression not rerun. No remote GitHub verification or push. User's HF3 Firefox feedback is positive, not exhaustive. Next user live test via Waybar/Control Center, compare metrics and verify close/reopen and theme exit; then TEST 8.

## TEST 8 — SANDLINE Music

TEST 7 input archive SHA256 verified; user reported 10/10 live checklist items passed. 84 automated tests passed: new Music 13 (metadata, auto/manual choice, capability guards, unique D-Bus owner, seek/volume/shuffle/repeat, local and mocked TIDAL art, integration wiring); System 11, Control Center 6, monitor 15, Waybar 12, session 7, Fastfetch PNG 7, Firefox 13 (unprivileged). Exact TEST 7 dry-run, upgrade and repeat under isolated nobody HOME passed; private environment and monitor rules, SSC keybind, private Firefox files, other four theme directories, system monitor, Fastfetch and wallpaper preserved, both launchers installed. Bash syntax and Python AST checked. GTK/Gio unavailable in build environment, so actual GTK rendering, session D-Bus IPC, SONE controls and album cover fetch have not been tested; no real media player or external cover request was made. Mocked D-Bus calls only; no full regression or Qt live validation. GitHub URL unavailable via web; no remote HEAD confirmation or push. Next: live test with SONE, then Notes & Tasks.

## TEST 9 — Notes & Tasks
12 headless tests passed: create/save/reopen, Unicode, Markdown, task/category filters, pin ordering, literal search, deletion, no overwrite, private creation modes, foreign schema/version refusal, symlink refusal, XDG location and launch wiring. GTK/Gio unavailable in build environment; actual UI and autosave signal handling remain live-test items. Upgrade test checks exact TEST 8 dry run, apply/repeat, existing SQLite bytes/data, SSC/private files, four themes and both art assets.

Results: 96/96 executed headless tests (12 Notes, 13 Music, 11 System, 6 Control Center, 15 Monitors, 12 Waybar, 7 Session, 7 PNG, 13 Firefox); exact TEST 8 → TEST 9 dry run, apply and repeat passed as nobody. Existing test SQLite database byte-identical and reopened with original note. Source doctor 737 managed files, zero issues. Actual GTK interface, keyboard interaction, end-to-end live autosave and close handling not verified. Other historical suites were not rerun here.

## 1.4.0-test.9-HF1 — Notes view-switch fix (2026-12-09)

User reported that clicking Aufgaben returned to Notizen in TEST 9. Native GTK3 signal test reproduced `Gtk.ToggleButton.set_active()` emitting `clicked`, causing recursive view changes in the original handler. The two view selectors are now ordinary GTK buttons with an explicit `view-active` CSS class, driven by `kind`; switching saves pending edits first, failed saves retain the existing view, and clicking the already active view is a no-op. No database schema, data path, widget launcher, theme, package or security changes. Exact SHA256-verified TEST 9 archive is the baseline. Five new view tests (including actual GTK3 button signals via ctypes/Xvfb) and twelve existing notes tests passed. Full PyGObject application UI is not tested here; user live check required before RC. No remote HEAD verification or push for this isolated hotfix.

HF1 upgrade validation: exact TEST 9 dry-run, upgrade and repeat as unprivileged user passed; existing SQLite note and completed task byte-identical, SSC keybind, private config and art retained. Source doctor 739/739.

## 1.4.0-test.9-HF2 — Notes checkbox colors (2026-12-09)

The maintainer confirmed HF1 view switching works and reported blue task checkboxes. Exact SHA256-verified HF1 archive used. Notes application CSS now explicitly styles the GTK3 `checkbutton check` node: coyote border for unchecked, sand fill and dark native check mark for checked, hover/focus and muted disabled states, plus indeterminate state. Scope is `.sand-notes` only (including Anheften, Erledigt and Erledigte ausblenden); no global GTK palette, data/schema, installer logic, dependencies or other widget changes. Native GTK3 CSS parsing and pixel checks passed under Xvfb with Adwaita and Adwaita-dark for unchecked, checked and disabled states. 12 SQLite/export and 5 view-switch tests passed. Full PyGObject application and actual Hyprland display remain untested; hover/focus not independently rendered. No remote HEAD check or push for this isolated change. Next: user confirms colors, then RC1 and outstanding full regression/Qt live checks.

HF2 upgrade verification: exact HF1 dry-run, upgrade and repeat as nobody passed; SQLite database byte-identical; SSC, private config, other themes and art retained. Source doctor 741/741.

### Final preparation checks (1.4.0)

RC1 archive checksum, source doctor, unchanged runtime comparison, isolated fresh/no-packages and RC1 upgrade/repeat passed. Local staged import fixture passed including guard rejection of wrong HEAD and dirty tree; GitHub not contacted successfully. See PUBLICATION.md for precise scope; 172 refers to RC1 executions, not a new final full test run.
