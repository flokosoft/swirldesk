#!/usr/bin/env bash
# Explicit optional installation; never restart services or alter PAM/config.toml.
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
ETC=/etc/greetd
WRAPPER="$ETC/swirldesk-field-greet"
BACKUP="$ETC/swirldesk-field-greet.pre-themed"
HF_BACKUP="$ETC/swirldesk-field-greet.pre-flightdeck"
STATE=/var/lib/swirldesk-greet
PREF="$STATE/theme"
[[ $(id -u) != 0 ]] || { echo 'Run as the desktop user, not root.' >&2; exit 1; }
fail() { echo "GREET: $*" >&2; exit 1; }
root_file() { sudo test -f "$1" && ! sudo test -L "$1" && [[ $(sudo stat -c '%u' "$1") == 0 ]] && [[ $((8#$(sudo stat -c '%a' "$1") & 022)) == 0 ]]; }
root_dir() { sudo test -d "$1" && ! sudo test -L "$1" && [[ $(sudo stat -c '%u' "$1") == 0 ]] && [[ $((8#$(sudo stat -c '%a' "$1") & 022)) == 0 ]]; }
check() {
    command -v tuigreet >/dev/null || fail 'tuigreet missing'
    getent passwd _greetd >/dev/null || fail '_greetd missing'
    root_dir "$ETC" || fail 'Unexpected greetd directory ownership'
    root_file "$ETC/config.toml" || fail 'Unexpected config.toml ownership'
    sudo python3 -I -c 'import tomllib; d=tomllib.load(open("/etc/greetd/config.toml","rb")); assert d["default_session"]["command"]=="/etc/greetd/swirldesk-field-greet" and d["default_session"]["user"]=="_greetd", "Unexpected greetd configuration"'
    root_file "$WRAPPER" || fail 'Existing FIELD greeter missing or not root-controlled'
    sudo test -x /usr/local/bin/swirldesk-session || fail 'Session wrapper missing'
    if sudo cmp -s "$ROOT/greetd/swirldesk-field-greet" "$WRAPPER"; then echo 'Known FIELD greeter';
    elif sudo cmp -s "$ROOT/greetd/swirldesk-themed-greet" "$WRAPPER"; then echo 'Themed greeter already installed';
    elif sudo cmp -s "$ROOT/greetd/swirldesk-themed-greet-v1" "$WRAPPER"; then echo 'Known previous themed greeter';
    elif sudo cmp -s "$ROOT/greetd/swirldesk-themed-greet-v2" "$WRAPPER"; then echo 'Known previous themed greeter';
    elif sudo cmp -s "$ROOT/greetd/swirldesk-themed-greet-v3" "$WRAPPER"; then echo 'Known previous six-theme greeter';
    else fail 'Unknown installed greeter; inspect differences before migration'; fi
}
known_previous() {
    local f
    for f in swirldesk-field-greet swirldesk-themed-greet-v1 swirldesk-themed-greet-v2 swirldesk-themed-greet-v3; do
        sudo cmp -s "$ROOT/greetd/$f" "$1" && return 0
    done
    return 1
}
install_palette() {
    local source="$1" palette="$2" tmp
    if sudo test -e "$palette" || sudo test -L "$palette"; then
        root_file "$palette" && sudo cmp -s "$source" "$palette" || fail "Unknown existing palette: $palette"
    else
        tmp=$(sudo mktemp "$ETC/.swirldesk-palette.XXXXXX")
        if ! sudo install -T -o root -g root -m 0644 "$source" "$tmp" || ! sudo mv -Tf "$tmp" "$palette"; then
            sudo rm -f -- "$tmp"; fail 'Palette installation failed'
        fi
    fi
}
replace_wrapper() {
    # Fixed root-owned directory; temporary name allocated by root, atomic replacement.
    local tmp
    tmp=$(sudo mktemp "$ETC/.swirldesk-greet.XXXXXX")
    if ! sudo install -T -o root -g root -m 0755 "$1" "$tmp" || ! sudo mv -Tf "$tmp" "$WRAPPER"; then
        sudo rm -f -- "$tmp"
        fail 'Wrapper installation failed'
    fi
}
case "${1:-check}" in
    check) check ;;
    install)
        check
        command -v setvtrgb >/dev/null || fail 'setvtrgb missing (kbd); FLIGHTDECK palette not installed'
        if sudo test -e "$BACKUP" || sudo test -L "$BACKUP"; then
            root_file "$BACKUP" && sudo cmp -s "$ROOT/greetd/swirldesk-field-greet" "$BACKUP" || fail 'Unexpected existing backup'
        else
            sudo cmp -s "$ROOT/greetd/swirldesk-field-greet" "$WRAPPER" || fail 'Cannot establish original backup'
            sudo install -T -o root -g root -m 0755 "$WRAPPER" "$BACKUP"
        fi
        if ! sudo test -e "$STATE" && ! sudo test -L "$STATE"; then sudo install -d -o root -g root -m 0755 "$STATE"; fi
        root_dir "$STATE" || fail 'Unsafe preference directory'
        if ! sudo test -e "$PREF" && ! sudo test -L "$PREF"; then
            sudo install -T -o "$(id -u)" -g "$(id -g)" -m 0644 /dev/null "$PREF"
        fi
        [[ ! -L "$PREF" && -f "$PREF" && $(stat -c '%u:%a:%h' "$PREF") == "$(id -u):644:1" ]] || fail 'Preference not owned by this user or unexpected permissions'
        sudo -u _greetd test -r "$PREF" || fail 'Preference not readable by greeter'
        # Retain exact pre-FLIGHTDECK launcher, independently of original FIELD recovery.
        if sudo test -e "$HF_BACKUP" || sudo test -L "$HF_BACKUP"; then
            root_file "$HF_BACKUP" && known_previous "$HF_BACKUP" || fail 'Unexpected pre-FLIGHTDECK backup'
            if ! sudo cmp -s "$ROOT/greetd/swirldesk-themed-greet" "$WRAPPER"; then
                sudo cmp -s "$HF_BACKUP" "$WRAPPER" || fail 'Existing pre-FLIGHTDECK backup differs from current launcher'
            fi
        elif ! sudo cmp -s "$ROOT/greetd/swirldesk-themed-greet" "$WRAPPER"; then
            known_previous "$WRAPPER" || fail 'Cannot establish pre-FLIGHTDECK backup'
            sudo install -T -o root -g root -m 0755 "$WRAPPER" "$HF_BACKUP"
        fi
        install_palette "$ROOT/greetd/sandline-vt-palette" "$ETC/swirldesk-sandline-vt-palette"
        install_palette "$ROOT/greetd/flightdeck-vt-palette" "$ETC/swirldesk-flightdeck-vt-palette"
        replace_wrapper "$ROOT/greetd/swirldesk-themed-greet"
        python3 "$ROOT/scripts/greet-theme.py" sync
        echo 'Installed. No service restarted. Log out or reboot when ready.' ;;
    rollback-flightdeck)
        check
        root_file "$HF_BACKUP" && known_previous "$HF_BACKUP" || fail 'Pre-FLIGHTDECK backup not available'
        if sudo cmp -s "$HF_BACKUP" "$WRAPPER"; then echo 'Previous launcher already restored'; exit 0; fi
        sudo cmp -s "$ROOT/greetd/swirldesk-themed-greet" "$WRAPPER" || fail 'Current launcher is not the FLIGHTDECK version'
        replace_wrapper "$HF_BACKUP"
        echo 'Pre-FLIGHTDECK launcher restored. No service restarted. Palette and preference retained.' ;;
    restore)
        check
        root_file "$BACKUP" && sudo cmp -s "$ROOT/greetd/swirldesk-field-greet" "$BACKUP" || fail 'Original backup missing or unknown'
        replace_wrapper "$BACKUP"
        echo 'Original FIELD greeter restored. No service restarted. Preference retained.' ;;
    *) fail 'Usage: greet-theme-install.sh check|install|rollback-flightdeck|restore' ;;
esac
