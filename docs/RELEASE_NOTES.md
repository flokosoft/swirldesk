# SwirlDesk 1.7.0 — FLIGHTDECK

Adds the seventh theme: aviation-inspired dark slate, cyan instrumentation,
green status and an original generated aircraft-at-dawn wallpaper. Shared
wing artwork in native Waybar and Fastfetch; compact native floating Control
Center with live local system metrics; coordinated GTK, Kitty, Firefox chrome,
Hyprlock, Fuzzel, cursors and shared Music/Notes utilities.

- Seven themes, 2,048 SVG assets. Existing six themes' artwork and palettes are unchanged.
- No new runtime package introduced. The optional Waybar 0.16.0 Debian 13 amd64
  backport and corresponding sources are identical to the accepted 1.6.0 kit.
- Native tray menus retained, NetworkManager remains dynamic, local WireGuard
  helper is reused. Static app replacement icons do not guarantee badges or attention.
- Private data and local files are not part of this source. Unknown changes stop
  upgrade; no automatic APT/backport, monitor, greeter or Firefox profile migration.
- Maintainer approved the FLIGHTDECK Test.2 appearance after testing on the ThinkPad;
  this is user-reported design acceptance, not independent exhaustive verification of
  every live function or a complete clean Debian APT/GUI installation.
- Public edition is brand-neutral; original graphics and code follow MIT,
  external works retain their own licenses. The aircraft wallpaper is generated art,
  not an official product image. No private Heritage graphic is included.

See [FLIGHTDECK](FLIGHTDECK.md), [installation](INSTALLATION.md), and
[validation](VALIDATION.md). Publish only after checking the exact GitHub base
and reviewing the staged diff. No publication is performed by preparing the source.
