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
