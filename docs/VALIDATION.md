# Validation — SwirlDesk 1.7.1

Scope: exact public 1.7.0 baseline; nine byte/mode-identical runtime paths
promoted from the maintainer-accepted FLIGHTDECK HF1. All other changes
are version, documentation, tests and manifest. The six other theme
trees, artwork, 2,048 SVGs, icon/cursor component versions and optional
Waybar backport are unchanged.

- Maintainer reported that the requested Greetd and Thunar fixes now fit.
  This is user-reported live acceptance of the HF1, not an independent
  full public GUI, PAM, console or fresh Debian APT test.
- GTK3 CSS provider parsed FLIGHTDECK without diagnostics. GTK4 parser is
  unavailable in the preparation environment.
- Seven-theme greeter regression: AUTO/fixed, fallback, exact legacy
  palettes and login arguments, FLIGHTDECK VT colours and VGA reset.
  Simulated sudo migration, previous-launcher backup, repeat, rollback,
  unknown launcher/palette refusal and unchanged greetd configuration.
- Fresh --no-packages and exact public 1.7.0 -> 1.7.1 upgrades with and
  without the accepted desktop hotfix, repeat, conflict-free dry-run,
  unknown WG/artwork edits refused and private files retained. No real
  service commands or system installation during fixture tests.
- 1.7.0's prior icon, image and all-theme integration validation remains
  applicable to unchanged components. The same optional Waybar binary
  and corresponding sources retain their original checksums; no rebuild.

Source Doctor and exact Git-tree patch replay are required before delivery.
The remote base must be verified via SSH before staging; preparing a patch
does not publish it. Do not copy the public tree over a private running
installation or force conflicts.
