## 1.4.1-test.2 — Adjacent SANDLINE utility buttons (2026-12-10)

Based on the SHA256-verified 1.4.1-test.1 archive. At the maintainer's request, Music and Notes now sit next to each other after the workspaces on the left, with matching minimum content widths, padding and height, 4px combined inner margin and larger outer margins. CPU and the remaining system modules stay on the right; the flexible center and title limit are retained. `SUPER + M` opens Music and `SUPER + N` opens Notes only in SANDLINE. Existing `SUPER + SHIFT + M` (notifications) and shared keybinds remain unchanged. Tooltips and shortcut help reflect both bindings. No new dependencies, no changes to widget implementations, database, Firefox/SSC, monitors or other themes. Live Waybar hitboxes and private keybind conflicts still require verification. Remote HEAD not checked, no push. See WAYBAR_UTILITIES_AUDIT.md.

## 1.4.0-test.6-HF2-PNG2 — SANDLINE wallpaper (2026-12-09)

Exact SHA256-verified PNG1 baseline. The maintainer approved the live Fastfetch PNG appearance and requested a matching desktop wallpaper. Replace only the managed SANDLINE default `wallpapers/Sandline/dune-horizon.jpg` with the newly generated desert artwork, converted from the original 1672x941 PNG to 2560x1440 JPEG (resampled, not native 1440p). Keep its path so SANDLINE theme selection, saved managed wallpaper path, and Hyprlock use the replacement without config edits. Installer backs up the old managed file; existing personal copies under Bilder/Wallpapers and custom wallpaper state are not overwritten. Re-select SANDLINE to refresh the running swaybg; existing fill mode may crop on 16:10. Fastfetch image, Firefox/SSC, other themes, monitor config and greeter unchanged. Firefox HF3 still open. No remote push. Local graphical desktop and lock-screen verification remain pending.

## 1.4.0-test.6-HF2-PNG1 — SANDLINE PNG visual test

Focused build from exact verified HF2. Approved desert artwork is a local transparent PNG, with real Fastfetch data and automatic `swirlfetch` image selection in local Kitty. All text configurations remain unchanged, and non-Kitty/explicit calls fall back to text. See `docs/SANDLINE_PNG.md`. Seven targeted tests passed; visual live test pending. Firefox HF3 remains open, no SSC or Firefox-profile changes. No new dependencies or remote push.

# 1.4.0-test.2 — SSC Firefox compatibility (2026-12-09)

Owner dry-run on test.1 stopped without changes: local keybinds.conf differs only in `$browser = /usr/local/bin/ssc-firefox` instead of `$browser = firefox`. Preserve this exact byte-level variation on upgrade, without modifying the default source binding. Other unknown edits, symlinks and obsolete monitor configurations still trigger the existing guards. No SSC, theme, monitor or system changes. Next: source doctor, dry-run, upgrade only without conflicts, verify wrapper binding, select SANDLINE and test visually. GitHub HEAD not independently verified; no push.

---

# SwirlDesk 1.4.0-test.1 — SANDLINE Core

2026-12-09 · TEST, not production-approved. Base: supplied 1.3.1 archive, commit comment a21316f4fe1234d96e58ffd93b934ca20924abdb; original source doctor 530/530. Current remote HEAD could not be independently retrieved.

Fifth selectable desktop theme: `swirldesk-sandline`. Own 21-line, three-color text dune Fastfetch logo and real Fastfetch modules, Kitty, native Fuzzel, Waybar, Hyprland decorations, Dunst, GTK3/4 CSS, small icon overlay, Hyprlock, and original procedural landscape wallpaper. Use Super+Shift+T. Existing active theme remains selected on upgrade; normal session startup and monitor configuration remain unchanged. No new package, root action, service or dependency introduced. SANDLINE uses existing generic Control Center. Existing greeter untouched: AUTO currently falls back to FIELD for SANDLINE; fixed palette remains unchanged. Qt, notes, desktop widgets and dedicated login palette are later phases. No actual graphical session validation; Fastfetch installed-version compatibility needs live test.

Fastfetch dispatch: `swirlfetch` and managed `~/.config/fastfetch/config.jsonc` link switch with theme; private standalone file or external link preserved. Nerd Font icons require existing font; fallback: `fastfetch --config ~/.config/swirldesk/themes/swirldesk-sandline/fastfetch/plain.jsonc`. New Kitty windows and newly started GTK apps are the intended first validation. No autostart windows.

Upgrade: separate extracted source, normal user, `./bin/swirldesk-doctor --source`, `./install.sh --upgrade --no-packages --dry-run`, then only if no conflict `./install.sh --upgrade --no-packages`. Keep prior archive and private backup. Switch back to previous theme via Super+Shift+T if appearance is wrong. Do not copy over installed tree or force conflicts.

## Live checklist

- Select SANDLINE; inspect `hyprctl configerrors`.
- New Kitty window, run `swirlfetch` and `fastfetch`; compare dunes, icon alignment, colors and current values.
- Check Waybar on laptop and dock outputs, launcher, notifications, Thunar, lock/unlock.
- Switch through all prior themes; verify previous visuals and wallpaper.
- Logout/login and custom wallpaper restore; dock/undock without modifying local rules.
- Optional future phase: Notes, live widgets, Qt styling and greeter only after core validation.

Artwork: procedural dune panorama created for this test (not a cropped mockup); icon and GTK base adapted from existing FIELD resources. No font files bundled. Existing assets retain their prior redistribution caveat.


## 1.4.0-test.4 — 2026-12-09
Supersedes flawed TEST 3; based on exact TEST 2, not reconstructed 1.3.1. Preserve SSC wrapper, SANDLINE wallpaper/lock/Fastfetch and monitor profiles. Fastfetch hex colors replaced by equivalent ANSI RGB. All five themes synchronize icon selection; new Debian/Graphite place/device overlays; existing FIELD/MATRIX retained. Greetd SANDLINE is optional and separately installed via greet-theme-install.sh check/install; no PAM/config/session/service change. Existing fixed mode retained. TEST 3 is not a supported upgrade baseline; conflicts must stop. No graphical or real greetd validation.

## 1.4.0-test.5 — native Control Center (2026-12-09)
TEST 4 user reported 8/8 live checks (all five icon palettes, GSettings installed, Fastfetch error gone, SANDLINE greeter). This is user confirmation, not exhaustive regression. TEST 5 uses exact verified TEST 4 archive. GitHub HEAD unavailable; no push. The new GTK3 panel is accessible through existing Super+Space / Waybar brand; a second invocation focuses the existing Gtk.Application in the same session, Escape closes. Nine pages: overview, appearance, displays, network, audio, Bluetooth, power, login, about. CPU from /proc/stat deltas (first sample N/A), RAM from MemAvailable, root storage, battery, NetworkManager physical links, default audio, Bluetooth controller, active monitor geometry and login preference. Poll every three seconds when idle, bounded commands in one worker, no external traffic/daemon; unknown values N/A. No root calls or new settings store. Buttons launch existing tools, then close panel. Missing programs disabled. Monitor button opens existing native-rules information, NOT a new monitor editor. Power delegates to existing menu; greeter setting delegates to existing menu, no system install/restart. GTK missing -> existing Fuzzel menu. Theme-scoped floating/center rule; local common windowrules/keybinds untouched. Fixed dependencies added: libglib2.0-bin, gsettings-desktop-schemas, dconf-gsettings-backend (no-packages skips them). No changes to greeter, icons, Fastfetch, SSC or monitor logic. GTK rendering not testable in container (PyGObject missing). Next: source doctor, dry-run, upgrade, open via both entry points, check configerrors, all nine pages, values and delegated actions, Escape/reopen, change theme, check other Control Centers; never test shutdown/reboot with unsaved work. Qt, prompt, widgets, notes later.


## 1.4.0-test.7 — SANDLINE System Monitor

Baseline: exact SHA256-verified 1.4.0-test.6-HF3 archive. The maintainer reported Firefox now fits (positive live feedback, not separate validation of every theme or SSC security property). PNG Fastfetch and wallpaper retained. Qt live check remains open. GitHub URL could not be opened; no remote HEAD verification or push.

New native GTK3/Cairo on-demand system monitor (`swirl-system`): CPU counter deltas, RAM MemAvailable, physical network RX/TX byte counter deltas, root filesystem usage, selected CPU hwmon/thermal sensor, battery/AC and uptime. 60 bounded samples at approximately one second, graphs reset on reopening, gap for missing data, network graph auto-scales. No logging of telemetry, network calls, background service or autostart. GTK application ID enables single instance in a normal D-Bus session; closing/Escape or switching away from SANDLINE ends the application. Movable floating window, no workspace pinning. SANDLINE Waybar CPU/RAM/disk left-click opens it; right-click retains btop. Overview of native Control Center adds a separate launcher and retains btop. Existing package core already includes GTK3 and python3-gi-cairo; on no-packages upgrades install missing packages manually if needed. Other themes, monitor config, session, greeter, SSC and Firefox unchanged. No writes to /proc or /sys. Network totals include physical interfaces only, no tunnel/bridge double-counting; unsupported sensors show N/A. No CPU/GPU process management. Next: live test system monitor, then TEST 8 music widget.


## 1.4.0-test.8 — SANDLINE Music

TEST 8 adds SANDLINE Music, a separate native MPRIS window. See SANDLINE_MUSIC.md for SONE, optional cover network access, controls and live verification. TEST 7 user-confirmed 10/10.
