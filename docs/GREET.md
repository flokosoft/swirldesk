# SwirlDesk GREET — seven-theme integration (1.7.1)

Optional integration for an existing supported SwirlDesk FIELD greetd
setup on Debian 13. The ordinary desktop installer never changes the
system login configuration. This migration recognizes
`/etc/greetd/config.toml` using `/etc/greetd/swirldesk-field-greet` with
user `_greetd` and an exact known root-controlled launcher. Other
configurations are refused. No PAM, session command, remember cache, VT
assignment, or display-manager service changes. New machines first need
an explicitly configured FIELD greeter (see [legacy instructions](../greetd/README.md)).
A pristine system greeter is outside this migration's scope.

## Optional system migration

After upgrading the desktop as a normal user:

```bash
~/.config/swirldesk/scripts/greet-theme-install.sh check
~/.config/swirldesk/scripts/greet-theme-install.sh install
```

Only run install if check succeeds and the migration is wanted. The
check uses sudo for inspection. Install requires existing tuigreet and
setvtrgb (kbd), retains the original known FIELD backup
`/etc/greetd/swirldesk-field-greet.pre-themed` and creates a separate
exact pre-FLIGHTDECK launcher backup
`/etc/greetd/swirldesk-field-greet.pre-flightdeck` when migrating an
older wrapper. Unknown wrappers, backups or palettes are refused.
Known previous six-theme and earlier wrappers are recognized. The
launcher and palette writes are atomic individually; the operation
is not a whole-system transaction. The palette files and preference
are retained on rollback. No service is restarted. Save work and
check at the next regular login; no immediate logout is required.
If the accepted seven-theme greeter is already installed and working,
do not rerun the system migration.

## Selection

Use the existing login-theme menu or CLI as the desktop user:

```bash
python3 ~/.config/swirldesk/scripts/greet-theme.py status
python3 ~/.config/swirldesk/scripts/greet-theme.py auto
```

Alternatively select a fixed theme: field, matrix, debian, graphite,
sandline, tseries or flightdeck. AUTO follows the desktop theme;
FIXED is not changed by later desktop selection. The greeter reads the
preference at its next start. One explicitly provisioned desktop user
may write the regular 0644 preference under the root-owned
`/var/lib/swirldesk-greet` directory. Malformed or missing preference
falls back to FIELD. No sourcing or evaluating input. FIELD, SANDLINE
and FLIGHTDECK use dedicated VT palettes; others use VGA colours.
FLIGHTDECK uses dark slate, cyan and green. VGA reset is best effort
on greeter exit. Existing tuigreet authentication-related flags and
session wrapper remain identical.

## Recovery

To restore the exact previous known launcher after migration:
```bash
~/.config/swirldesk/scripts/greet-theme-install.sh rollback-flightdeck
```
If no corresponding backup exists, stop and investigate. The original
FIELD launcher can separately be restored using:
```bash
~/.config/swirldesk/scripts/greet-theme-install.sh restore
```
Use a free TTY (e.g. Ctrl+Alt+F2) if necessary and authenticate normally.
No service is restarted by recovery. A pre-FLIGHTDECK launcher does not
recognize FLIGHTDECK preference tokens and will use its original fallback;
choose an older supported login theme if needed. The original FIELD
recovery and preference are retained. The historical FIELD installer
refuses to overwrite a themed migration.

## Validation

The maintainer confirmed the requested FLIGHTDECK login colour and
Thunar menu fixes on the accepted HF1. Tests use temporary preference
files, mock tuigreet/setvtrgb and simulated sudo/system paths; seven
palettes, fixed/AUTO and fallback behaviour, identical legacy arguments,
palette reset, known-wrapper migration, repeat, rollback and unknown
wrapper/colour refusal. These are not exhaustive real PAM, graphical or
clean-system install tests.

Historical note: FLIGHTDECK 1.7.0 intentionally omitted greeter integration;
1.7.1 implements it without changing the existing six palettes.
