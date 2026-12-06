# SwirlDesk 1.3.1 — Hyprland Only

Debian 13 · Hyprland · FIELD, MATRIX, DEBIAN, GRAPHITE. A consolidated desktop with native monitor rules, automatic dock/mobile management, theme-specific Waybar and visuals, and optional themed greetd/tuigreet. KDE Plasma is no longer supported.

## What's new since 1.1.2

- GRAPHITE activation repaired; DEBIAN and GRAPHITE default to `wallpapers/WaveWNord/wave-Dark-nord-debian.jpg`.
- Optional four-theme login palettes with AUTO/fixed selection in the Control Center.
- Plasma source and installer options retired; known retired files backed up, modified local files protected. No automatic APT purge.
- Portal session environment synchronization, Dunst bus ownership check via busctl, independent MATRIX visual startup.
- Ordered logout stops portal frontend/backends before Hyprland exit; portal start-limit recovery on login. A normal logout/login cycle was verified on the user's ThinkPad.

## Installation / upgrade

From a separate clean checkout or extracted release directory as the normal user (not sudo):

```bash
./bin/swirldesk-doctor --source
./install.sh --upgrade --no-packages --dry-run
./install.sh --upgrade --no-packages
```

Only run the last command after a conflict-free dry run. Fresh Debian 13 installation: `./install.sh --fresh` (optional `--enable-backports`). Install Nerd Fonts separately; font files are not included. Do not copy release files directly over the running installation or apply historical overlays. See [installation and recovery](docs/INSTALLATION.md).

Super+Shift+T selects the desktop theme; Super+Shift+E and the power menus use ordered logout. MATRIX effects respect user preferences and AC gating. The optional [greetd migration](docs/GREET.md) is a separate, reversible system step for an existing supported FIELD greeter; do not reinstall it merely to update this release. Personal monitor profiles, visual preferences, KVM configuration and credentials remain local.

## Validation and limitations

The owner reported successful local operation of 1.3.1 and approved publication preparation on 2026-12-06. Normal logout/login was verified in the log; this is not exhaustive graphical, crash, fresh APT or screencast validation. The portal initialization remains bounded and synchronous before Waybar; compositor crashes, raw exit and simultaneous graphical sessions are not covered by the ordered logout. Historical MATRIX overlays are not supported. See [validation](docs/VALIDATION.md) and [session lifecycle](docs/SESSION_LIFECYCLE.md).

[Release notes](docs/RELEASE_NOTES.md) · [Changelog](docs/CHANGELOG.md) · [Monitor management](docs/MONITORS.md) · [Project state](docs/PROJECT_STATE.md) · [Handoff](docs/HANDOFF.md) · [Decisions](docs/DECISIONS.md). Review rights to included assets before redistribution.
