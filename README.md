# SwirlDesk 1.7.1

A configurable Debian 13 / Hyprland desktop environment, with seven coordinated themes: FIELD, MATRIX, DEBIAN, GRAPHITE, SANDLINE, T-SERIES and FLIGHTDECK.

- FLIGHTDECK: aviation-inspired slate and cyan, original generated aircraft wallpaper, coordinated wing emblem, compact floating Control Center.
- Unified application, folder, device and status icons in every theme.
- Native Waybar tray, with theme-matched Signal, Nextcloud and Bitwarden symbols on Waybar 0.16.
- Dynamic NetworkManager LAN/Wi-Fi status and consistent Waybar status colours.
- Music (MPRIS), Notes & Tasks (local SQLite), Control Center and System Monitor; shared data and theme-specific colours.
- Optional GTK, Qt, Firefox chrome and greetd integration; existing local configurations remain protected.

## Install / upgrade

Use a separate source checkout or extracted archive and a regular desktop user, never root. Verify the source:

```bash
./bin/swirldesk-doctor --source
```

Fresh Debian 13: `./install.sh --fresh` (optional `--enable-backports` explicitly enables official Debian backports). For existing installations, back up your data, close Notes & Tasks and run:

```bash
./install.sh --upgrade --no-packages --dry-run
```

Only if no conflicts are reported and all dependencies are installed:

```bash
./install.sh --upgrade --no-packages
```

Never overwrite a running installation with an archive. Unknown edits require a deliberate merge. Local Notes, Firefox profiles, monitor state and credentials must not be published. Fonts are not bundled; install your preferred Nerd Font separately.

## Waybar

Debian 13's Waybar 0.12.0 remains usable with its supported modules but does not support tray icon overrides; FLIGHTDECK’s full tray styling is designed for Waybar 0.16. An optional separately built Debian 13 amd64 Waybar 0.16.0 package, with corresponding Debian source and build metadata, is supplied as release attachments. See [Waybar](docs/WAYBAR_BACKPORT.md). SwirlDesk does not install this package automatically or add testing/unstable binary repositories.

FLIGHTDECK is a desktop theme, not a simulator or an official aircraft-manufacturer product. Since 1.7.1, the optional SwirlDesk greetd/tuigreet integration also supports FLIGHTDECK, and GTK popup/context-menu states match the desktop palette. See [Greeter](docs/GREET.md) for a separate, explicit system migration; the desktop installer does not change the system greeter. Fully restart Firefox after a theme switch; existing registered, unmodified profile CSS is synchronized.

## Daily use

- Super+Shift+T: select theme; reopen GTK applications after a theme change if needed.
- Super+Space: Control Center.
- Super+M: Music; Super+N: Notes & Tasks.
- Click the adjacent Music and Notes buttons in Waybar; the workspace group remains central in MATRIX.
- `swirlfetch`: original terminal artwork in SANDLINE, T-SERIES and FLIGHTDECK, text fallback elsewhere.
- Super+Shift+E: ordered logout.

[FLIGHTDECK](docs/FLIGHTDECK.md) · [Installation and recovery](docs/INSTALLATION.md) · [Unified icons](docs/UNIFIED_ICONS.md) · [Notes](docs/SANDLINE_NOTES.md) · [Music](docs/SANDLINE_MUSIC.md) · [Monitors](docs/MONITORS.md) · [Firefox](docs/FIREFOX.md) · [Qt/cursor](docs/SANDLINE_DESIGN.md) · [Greeter](docs/GREET.md) · [Release notes](docs/RELEASE_NOTES.md)

## License

MIT for SwirlDesk's own code, graphics, icons and cursors. External programs and icon-theme fallbacks retain their own licenses. The optional Waybar package is a separate work under its upstream and Debian packaging terms; see its included copyright information. [Asset information](docs/ASSET_REVIEW.md).
