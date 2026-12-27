# SwirlDesk GREET 1.2.0 TEST

Optional upgrade for the existing SwirlDesk FIELD greetd integration on Debian 13. The ordinary master installer never changes system login configuration. This first implementation supports the existing `/etc/greetd/config.toml` pointing at `/etc/greetd/swirldesk-field-greet` with user `_greetd`; other configurations are refused. No PAM, session command, remember cache, VT assignment, or display-manager service changes. New machines first need an explicitly configured FIELD greeter (see `greetd/README.md`); a pristine system greeter is outside this migration's scope.

## Install and recover

After upgrading the desktop as a normal user:

```
~/.config/swirldesk/scripts/greet-theme-install.sh check
~/.config/swirldesk/scripts/greet-theme-install.sh install
```

The check uses sudo for inspection. Installation backs up the exact known FIELD launcher at `/etc/greetd/swirldesk-field-greet.pre-themed` and replaces only the launcher atomically. It provisions `/var/lib/swirldesk-greet/theme` (root-owned directory, one designated local user's 0644 regular file). Existing valid preferences are kept. No service is restarted. Save work and log out, or reboot to test. If the check refuses an unknown launcher or configuration, stop; do not overwrite it. Recovery from Ctrl+Alt+F2 (or another free TTY), after login:

```
~/.config/swirldesk/scripts/greet-theme-install.sh restore
```

Reboot after restore. The original FIELD launcher is restored, and the preference file/backup are retained. The historical FIELD installer refuses to overwrite a themed migration; use this restore path. In emergency, a system administrator can restore the known backup to the original launcher path (`sudo install -T -o root -g root -m 0755 /etc/greetd/swirldesk-field-greet.pre-themed /etc/greetd/swirldesk-field-greet`) and reboot.

## Control Center

FIELD: LOGIN; MATRIX: login theme; DEBIAN/GRAPHITE: SESSION login theme. All use the same Fuzzel menu. AUTO follows the last successful theme selection in Hyprland; fixed FIELD/MATRIX/DEBIAN/GRAPHITE is not overwritten by later theme switches. The greeter reads the preference at its next start. CLI: `python3 ~/.config/swirldesk/scripts/greet-theme.py status|auto|field|matrix|debian|graphite`. `sync` follows desktop state only in AUTO. No sudo is needed after provisioning. This is a machine-wide selection by one designated user, not per-account pre-login detection. Malformed/missing preference falls back to FIELD. No sourcing or evaluating user input. Other user accounts cannot use the writer unless explicitly reprovisioned. The legacy FIELD palette is used for FIELD; the other themes use standard ANSI colors, with best-effort VGA reset; actual console palette/contrast must be validated on the maintainer’s laptop. Tuigreet 0.9-compatible CLI only; no animated rain, wallpaper, graphical compositor or experimental new flags. The older session desktop entry label remains unchanged; it still launches the same existing session wrapper.

## Validation

`master/test_greet.py` uses temporary state and mock `tuigreet`/`setvtrgb`, tests four theme names and colors, authentication-related argument preservation, invalid input fallback, AUTO/fixed mode, symlink rejection and control entries. Run unprivileged. Real system install, actual console palette and login/restore tests require Debian with the existing FIELD configuration. Do not treat simulated tests as real PAM or console validation.


## 1.5.0-test.1 — T-SERIES

1.5.0-test.1 adds auto:tseries/fixed:tseries (red VGA). The optional installer recognizes the previous exact wrapper, no restart.

## 1.7.0 — FLIGHTDECK desktop

FLIGHTDECK intentionally does not write the existing optional greetd preference on selection; no seventh greeter palette is installed. Other six greeter themes and any fixed preference stay as before.
