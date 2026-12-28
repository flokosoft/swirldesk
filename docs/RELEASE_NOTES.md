# SwirlDesk 1.7.1 — FLIGHTDECK maintenance

This patch completes the FLIGHTDECK colour integration introduced in 1.7.0.

- **GTK3 / Thunar:** consistent popup and context-menu colours, selection,
  hover, focus, separators and indicators.
- **GTK4:** matching popover and menu states.
- **Optional greetd / tuigreet:** the seventh login palette follows
  FLIGHTDECK in AUTO mode; fixed login-theme preferences stay intact.
  Explicit opt-in migration recognizes and backs up the old launcher and
  supports rollback; it neither changes PAM nor restarts greetd.
- No new runtime packages; seven themes and 2,048 SVG assets remain.
  Other six theme trees, all artwork and icons, and the optional Debian 13
  amd64 Waybar 0.16.0 backport and source kit are unchanged.

The maintainer confirmed the requested HF1 visual fixes on the ThinkPad.
The public release consolidates the exact accepted runtime delta. Isolated
upgrade and greeter regression tests passed; not an exhaustive independent
public installation or graphical/PAM validation.

Upgrade from a separate verified source checkout using the standard
installer with a conflict-free dry-run first. Do not overwrite local
configuration or private artwork. Existing supported SwirlDesk greetd
users who want the new palette can separately run the documented
check/install; no action is required if the updated greeter already works.
Close and reopen Thunar after any active file operations finish.

See docs/INSTALLATION.md, docs/GREET.md and docs/VALIDATION.md.
MIT public brand-neutral SwirlDesk edition; external components retain
their licenses. The optional Waybar package is not installed automatically.
