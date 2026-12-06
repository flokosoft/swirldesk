# 1.3.1 — owner-tested release candidate (2026-12-06)

The owner confirmed the installed release works and requested GitHub publication. Normal ordered logout at 17:16:55 and new-session portal readiness at 17:17:03 were recorded; initialization and readiness share the same one-second timestamp, not a subsecond measurement. Earlier manual ordered logout also succeeded. No individual checklist confirmation of every theme, reboot, notification, screencast or completed OS package cleanup was supplied. Runtime unchanged from 1.3.1 TEST. Last confirmed published version 1.1.2; remote HEAD unavailable here. Next: owner verifies exact base and reviews staged changes, then publishes commit/tag.

---

# 1.3.1 TEST

Focused portal recovery and normal logout change. User confirmed 1.2.0 greeter and 1.3.0 manual ordered logout test; full 1.3.1 graphical validation pending. Plasma autoremove completion not confirmed. See SESSION_LIFECYCLE.md.

---

# 1.3.0 TEST

Hyprland only is now the supported architecture. 1.3.0 TEST; Plasma removal from system still open. See HYPRLAND_ONLY.md for exact scope.

---

# 1.2.0 TEST — 2026-12-06

1.1.3 HF1 user-confirmed. New optional GREET feature: FIELD/MATRIX/DEBIAN/GRAPHITE, AUTO/fixed, shared menu, system launcher backup. Desktop master upgrade is separate from system migration. Live greeter checks pending; GitHub not changed.

# 1.1.3 TEST HF1 — Nord wallpaper correction

User corrected the desired shared wallpaper to `wallpapers/WaveWNord/wave-Dark-nord-debian.jpg`. Prior 1.1.3 TEST is superseded; no GitHub publication or graphical verification of HF1 yet.

# 1.1.3 TEST — theme correction

User confirmed GitHub push of 1.1.2 and requested GRAPHITE activation and shared DEBIAN/GRAPHITE wallpaper, retaining distinct Waybar designs. Current source based on final 1.1.2 archive. Real graphical validation pending. Greetd theme support remains a separate future feature. Remote HEAD could not be independently retrieved for this build; no push made.

# 1.1.2 — publication candidate, 2026-12-06

User confirmed installed 1.1.2 works and requested publication. Sporadic slow MATRIX login not reproduced after reboot. No additional code changes; documentation and manifest promotion only. Complete all-theme graphical matrix and fresh install remain unverified. Next: optional system-level greetd theme selection (FIELD/MATRIX/DEBIAN/GRAPHITE), with explicit policy and safe fallback. GitHub push not yet performed.

# 1.1.2 TEST — 2026-12-06

1.1.1 installed per user; sporadic missing DEBIAN Waybar and absent watcher observed. Manual 0.3 watcher log shows successful dock/mobile transitions and requested UI operations, not graphical verification. Failure cause not reproduced. 1.1.2 hardens the known exit path; no geometry, workspace targets, theme designs or installer policy changed. Live upgrade and repeated dock/undock, autostart, suspend and all themes remain open.

# 1.1.1 TEST — 2026-12-06

User confirmed manual FIELD workspace and duplicate Waybar fixes. Shared session-scoped Waybar restart helper now used at login, UI restart, theme switch and managed topology change. Monitor geometry, local profile, workspace targets, visual assets and Plasma unchanged. No final release approval; live repeated dock/undock in all four themes pending.

# Project state — 2026-12-06

**1.1.0 TEST**: integrated native monitor management from the user-confirmed local v0.2 migration. Root issue isolated by minimal Hyprland test and disabling xfsettingsd in normal session. User confirmed local dock/undock, visual/workspace manager and final local integration (“läuft alles”); individual live checks not separately recorded. Source basis is user handoff commit d8f9c92e8a70fe61d76f7a968e0cefefa3a327e1 plus the supplied integration patch and manager. Final release installer changes require live validation. See MONITORS.md and VALIDATION.md. No GitHub push.

## Historical 1.0.0 baseline

Version: **1.0.0**, final consolidated baseline of RC2. RC2 live dry-run and actual upgrade confirmed by user. Final additions: read-only master doctor, release tooling and handoff documentation. Installer logic and visual assets unchanged.

| Area | Version / status |
|---|---|
| Debian and Graphite Hyprland | Original integrated themes |
| FIELD Hyprland | v1.2 |
| FIELD Plasma | v0.9.3.7; earlier shortcuts/tray confirmed working |
| MATRIX Hyprland | v0.9.1; development releases accepted, RC2 upgrade confirmed |
| MATRIX Plasma | v0.6.0; development stand accepted, full fresh KDE test open |
| Master installer | RC2 algorithm; final release inventory updated |
| Fonts | External JetBrainsMono Nerd Font |

## Open checks and limits

- Final 1.0.0 live upgrade; real fresh Debian 13 with APT/backports; optional Plasma dependencies and full activation; full monitor/AC/DPMS transitions and runtime doctor output. User feedback on individual releases is not exhaustive test evidence.
- Waybar 0.12 does not reliably override app pixmaps. Plasma tray QML is version sensitive (6.3.5). No global compositor replacement, PAM or login manager changes. Screensaver is not a security lock.
- Personal state, monitor profiles, VPN credentials, VM and RDP secrets, fonts and installed applications outside package list are not restored by source alone. Optional packages may fail and are reported separately. No license for original artwork is asserted.
- Historical per-overlay templates/tests are not all valid against consolidated files. Preserve them as history, not runtime installers. See `DEVELOPMENT.md` for supported tests.
