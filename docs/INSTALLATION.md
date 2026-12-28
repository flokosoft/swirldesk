## 1.4.0 — release preparation (2026-12-09)

Base: verified RC1 archive SHA256 `cdd3e0b9fdac7eb5ec0984393d3e16ce1e009458e16564b80aead20f78a8c442`. Maintainer reported 21/21 successful live acceptance checks (including Qt5/Qt6, all six themes, monitor dock/mobile, SSC Firefox, all three widgets, login and lock). This is user-reported, not an independently witnessed system run. No runtime, package-list, artwork or installer changes; only version, public-facing documentation and regenerated manifest. Historical first-name references generalized for publication. Feature freeze continues. Prepared source is not published or cleared for redistribution; no project LICENSE in supplied archive, historical assets need provenance and permission review, current GitHub HEAD not independently retrievable. Pristine Debian APT and independent resource benchmarks remain unverified. See PUBLICATION.md and ASSET_REVIEW.md. Original 1.3.1 Git archive identifies commit `a21316f4fe1234d96e58ffd93b934ca20924abdb`; reconcile remote via SSH before importing. No force push or history rewrite. All earlier entries are historical.

## 1.4.0-rc.1 — feature freeze / quality assurance (2026-12-09)

Exact SHA256-verified TEST 9-HF2 archive; user confirmed the Notes color fix. SANDLINE general GTK3/GTK4 accent controls and music checkbox styled, complete-theme-only menu, include-safe installer ordering. No new functionality, dependencies, data schema, other four theme assets, artwork, Firefox/SSC, greeter or monitor rule changes. See [RC1 audit](RC1_AUDIT.md) for current test results, limitations and live acceptance. Prior entries describe historical releases; do not treat old next-step notes as current. Final release is blocked on live acceptance, Qt/fresh APT checks or explicit scope decisions, and publication review. Remote HEAD unavailable; no push.

# 1.4.0-test.2 — SSC Firefox compatibility (2026-12-09)

## 1.4.0-test.6-HF1 — 2026-12-09

The maintainer reported TEST 6 SANDLINE cursor falling back to Hyprland's blue cursor. Adwaita worked; the installed local-share symlink and XCursor file were present. The additional `~/.icons/SwirlDesk-Sandline-Cursors` symlink to the existing local-share link fixed the cursor. User confirmed it also appeared after logging in again and moving over Waybar. This is user live feedback for the manual fix, not a live test of HF1 or of all TEST 6 features.

HF1 uses the exact SHA256-verified TEST 6 source. Installer and registration helper now support both icon locations, preserving equivalent chained aliases and private conflicting files. Both destinations are checked by the runtime helper before creating either link. The managed Hyprland configuration loads the theme cursor after common environment defaults; local environment.conf, monitor rules, SSC keybind and all cursor assets remain unchanged. Existing login initialization is retained and failures logged in startup.log. No native Hyprcursor, additional packages, greeter changes, or system configuration changes. Other themes retain their declared cursor assets; all-theme runtime switching and new-app environment propagation still need live testing. Existing sessions may retain cached pointer surfaces until a client requests a new cursor; relogin is recommended. Customized main Hyprland includes remain protected by the installer conflict guard.

Validation: six isolated cursor hotfix tests and seven session lifecycle tests passed. Exact TEST 6 dry-run, upgrade and repeat passed as nobody both with and without the manual alias, retaining private environment, monitor rule and SSC wrapper. Source integrity checked. Graphical Hyprland/GTK/Qt and full regression suite not run for HF1. GitHub HEAD unavailable (DNS failure); no push. Next: confirm HF1 and cursor across all themes, then TEST 7 system monitor. Qt live tests remain open unless separately confirmed.


Owner dry-run on test.1 stopped without changes: local keybinds.conf differs only in `$browser = /usr/local/bin/ssc-firefox` instead of `$browser = firefox`. Preserve this exact byte-level variation on upgrade, without modifying the default source binding. Other unknown edits, symlinks and obsolete monitor configurations still trigger the existing guards. No SSC, theme, monitor or system changes. Next: source doctor, dry-run, upgrade only without conflicts, verify wrapper binding, select SANDLINE and test visually. GitHub HEAD not independently verified; no push.

---

# SwirlDesk 1.4.0-test.1 — SANDLINE Core

2026-12-09 · TEST, not production-approved. Base: supplied 1.3.1 archive, commit comment a21316f4fe1234d96e58ffd93b934ca20924abdb; original source doctor 530/530. Current remote HEAD could not be independently retrieved.

Fifth selectable desktop theme: `swirldesk-sandline`. Own 21-line, three-color text dune Fastfetch logo and real Fastfetch modules, Kitty, native Fuzzel, Waybar, Hyprland decorations, Dunst, GTK3/4 CSS, small icon overlay, Hyprlock, and original procedural landscape wallpaper. Use Super+Shift+T. Existing active theme remains selected on upgrade; normal session startup and monitor configuration remain unchanged. No new package, root action, service or dependency introduced. SANDLINE uses existing generic Control Center. Existing greeter untouched: AUTO currently falls back to FIELD for SANDLINE; fixed palette remains unchanged. Qt, notes, desktop widgets and dedicated login palette are later phases. No actual graphical session validation; Fastfetch installed-version compatibility needs live test.

Fastfetch dispatch: `swirlfetch` and managed `~/.config/fastfetch/config.jsonc` link switch with theme; private standalone file or external link preserved. Nerd Font icons require existing font; fallback: `fastfetch --config ~/.config/swirldesk/themes/swirldesk-sandline/fastfetch/plain.jsonc`. New Kitty windows and newly started GTK apps are the intended first validation. No autostart windows.

Upgrade: separate extracted source, normal user, `./bin/swirldesk-doctor --source`, `./install.sh --upgrade --no-packages --dry-run`, then only if no conflict `./install.sh --upgrade --no-packages`. Keep prior archive and private backup. Switch back to previous theme via Super+Shift+T if appearance is wrong. Do not copy over installed tree or force conflicts.

---

# SwirlDesk 1.7.1 — Installation, upgrade and recovery

Run the central installer as the desktop user, not sudo, from a separate clean checkout or extracted archive. Never copy release files directly over the running tree. Back up your installed tree and personal configurations separately and privately. The installer uses sudo only for optional package operations.

## Fresh Debian 13

```bash
./bin/swirldesk-doctor --source
./install.sh --fresh
```

Optional `--enable-backports` explicitly authorizes adding official Debian 13 backports. Use `--no-packages` only if all dependencies are present. Install JetBrainsMono Nerd Font separately and ensure ~/.local/bin is in PATH. Debian theme is the initial default. Select any of the seven themes with Super+Shift+T. No automatic display manager, PAM or default shell changes. Real fresh APT install remains unverified. Plasma and the former `--plasma` option are retired. Do not apply historical overlays.

## Upgrade

```bash
./bin/swirldesk-doctor --source
./install.sh --upgrade --no-packages --dry-run
./install.sh --upgrade --no-packages
```

Run the third command only after a conflict-free dry run. The accepted FLIGHTDECK pilots can be consolidated when their managed paths match the release or exact known fingerprints. Do not copy the public tree over private Heritage artwork or a privately customized installation. If the private variant conflicts with public art, retain the private tree and merge deliberately; do not force or run an old pilot rollback against the new release. KEEP indicates protected local files; KEEP ALIAS means a verified historical alias. Unknown managed changes require deliberate review and merge, never force a conflict away. Known retired Plasma files are backed up and removed; modified retired files are preserved. System KDE packages and user KDE configuration are not automatically purged. See HYPRLAND_ONLY.md. Preserve GTK and Hyprland portal packages. Monitor JSON/conf and valid personal wallpaper cache remain local. Reselect DEBIAN or GRAPHITE to adopt the new standard Nord wallpaper. Use SwirlDesk logout (Super+Shift+E or power menu) for the next login. Check ~/.local/state/swirldesk/startup.log and monitor-manager.log.

## Optional login theme

Existing supported FIELD greetd installations can be migrated separately using `~/.config/swirldesk/scripts/greet-theme-install.sh check` and, if supported, `install`. See GREET.md for scope and rollback. For 1.7.0 users who want the new FLIGHTDECK login palette, run the explicit check/install once after the desktop upgrade. If the seven-theme greeter is already working (including the accepted HF1), no system migration is needed. No PAM changes or automatic greetd restart. For Thunar, close and reopen after file operations finish; if the GTK process still runs, quit it before reopening.

## Personal backup and recovery

Back up ~/.config/swirldesk/state, custom files and local configurations, ~/.config/hypr, ~/.local/state/swirldesk, existing home config links, VM/libvirt storage and definitions, RDP/VPN credentials, network connections, installed apps, SSH keys and user files separately as appropriate. Never publish them. Keep backups private; preserve symlinks. Installer backups are under ~/.local/state/swirldesk/master-backups/<timestamp>/ (changed.json, files/, and possibly home/). Source-copy failures roll back that phase; APT, link and wallpaper operations are not a single transaction. Inspect journal and restore matching old files/manifest/version deliberately. Retain the previous archive. See SESSION_LIFECYCLE.md for portal recovery. If normal logout fails, save work and use the documented recovery path.

Historical release notes remain in CHANGELOG.md; earlier installation instructions are superseded by this document.
