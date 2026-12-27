# Validation — SwirlDesk 1.7.0

Scope: isolated clean public release source; no live workstation, packages
or network changes by the release preparation.

- 2,790 manifest-managed paths (manifest itself is not self-hashed).
- Existing six theme trees are byte/mode/link identical to public 1.6.0.
- All seven icon trees regenerate byte-for-byte: 2,048 SVGs and seven indices;
  57 FLIGHTDECK cursor paths and the shared wing regenerate exactly.
- All 2,048 SVGs parse as XML, 34 raster assets decode, 110 Python sources
  parse as AST, 131 Bash scripts syntax-check, eight TOML files parse.
- Five all-theme widget test groups passed; real GTK3 CSS parsing passed
  for 14 Music/Notes palettes. Firefox 13 tests and session lifecycle
  seven tests passed.
- Isolated no-packages fresh installation, mocked theme selection/reselection,
  native icon/cursor/wallpaper/Fastfetch links; separate upgrades from
  public 1.6.0 alone and plus the exact Test.1/Test.2 pilots. Dry-run
  unchanged; normal application and repeat; protected SSC binding, dock,
  Notes fixture, Firefox profile, personal wallpaper and local config
  preserved. Unknown modified managed WG script stops dry-run. No private
  asset, runtime tree, font, key or local alias catalog added.
- The accepted Test.2 visual design is unchanged except release metadata
  in the icon index. The maintainer approved its appearance on the ThinkPad
  by message. Earlier isolated pilot tests checked GTK CSS parsing, graphic
  decode, modal rules/config and exact rollback; no claim of independent
  full compositor/GUI, application badge, GTK4 or fresh Debian APT checks.
- Optional Waybar backport remains the same validated separate package
  and corresponding sources from 1.6.0. No recompile or new dependencies.

Public release preparation is not publication. An exact-source-tree
and remote-main SSH verification is required before staging the patch
in a separate clean checkout. The live private edition is not the
public source tree; no force, reset or direct archive overwrite.
