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
