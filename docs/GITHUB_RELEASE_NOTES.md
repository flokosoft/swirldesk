# SwirlDesk 1.4.0 — SANDLINE

A complete fifth desktop theme for Debian 13 and Hyprland, focused on warm graphite, sand and gold.

## Highlights
- SANDLINE desktop, golden desert wallpaper, lock screen and Kitty Fastfetch artwork with text fallback.
- Custom icon palettes for all five themes; SANDLINE XCursor and Starship prompt.
- Native GTK Control Center, live system monitor, MPRIS music controller (SONE tested), local SQLite Notes & Tasks with Markdown export.
- Optional Firefox chrome integration for all five themes and optional Qt5/Qt6 palettes.
- Optional five-theme greetd/Tuigreet styling, improved GTK accent consistency and installer include ordering.
- Existing monitor/profile, local configuration and SSC compatibility safeguards retained.

## Install / upgrade
See README and docs/INSTALLATION.md. Use a separate clean checkout, normal desktop user, source doctor and a conflict-free dry run. The installer does not automatically configure PAM or greetd. Close Notes & Tasks and back up your data before upgrading.

## Validation and known limits
RC1 recorded 172 successful automated test executions; the maintainer reported all 21 live acceptance checks passing, including all five themes, Qt5/Qt6 and SONE. Final promotion changes version and documentation only. A pristine Debian 13 APT install and independent performance benchmarks have not yet been demonstrated. Qt configuration is opt-in; Firefox appearance requires explicit profile setup, and websites are not recolored. Notes data is local, not additionally encrypted.
