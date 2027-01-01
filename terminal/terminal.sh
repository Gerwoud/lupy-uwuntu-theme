#!/usr/bin/env bash
# Style your default GNOME Terminal profile: pixel font, navy retro colours.
# Undo: bash terminal.sh --revert   (restores the profile saved in ~/.local/state/lupy-uwuntu)
set -e
cd "$(dirname "$0")"
G=/usr/bin/gsettings
UUID=$($G get org.gnome.Terminal.ProfilesList default | tr -d "'")   # style your default profile in place
BASE=/org/gnome/terminal/legacy/profiles:/:$UUID/
BACKUP=~/.local/state/lupy-uwuntu/terminal-profile-backup.dconf; mkdir -p "$(dirname "$BACKUP")"

if [ "${1:-}" = "--revert" ]; then
  /usr/bin/dconf reset -f "$BASE"
  [ -s "$BACKUP" ] && /usr/bin/dconf load "$BASE" < "$BACKUP"
  echo "Terminal profile restored."; exit 0
fi

[ -f "$BACKUP" ] || /usr/bin/dconf dump "$BASE" > "$BACKUP"

P="org.gnome.Terminal.Legacy.Profile:$BASE"
$G set "$P" visible-name 'PixelBoy'
$G set "$P" use-system-font false
$G set "$P" font 'VT323 17'
$G set "$P" use-theme-colors false
$G set "$P" background-color '#0d1838'
$G set "$P" foreground-color '#fff1e8'
$G set "$P" bold-color-same-as-fg true
$G set "$P" cursor-colors-set true
$G set "$P" cursor-background-color '#ffccaa'
$G set "$P" cursor-foreground-color '#0d1838'
$G set "$P" cursor-shape 'block'
$G set "$P" cursor-blink-mode 'on'
$G set "$P" highlight-colors-set true
$G set "$P" highlight-background-color '#34497f'
$G set "$P" highlight-foreground-color '#fff1e8'
$G set "$P" palette "['#1a2444', '#ff4d6d', '#4fe08a', '#ffd84a', '#4aa8ff', '#c88cff', '#5fe0ff', '#e8e0d8', \
'#4a5a88', '#ff7a8f', '#8cf0b0', '#ffe98a', '#8cc8ff', '#e0b8ff', '#a8f0ff', '#ffffff']"
$G set "$P" use-transparent-background false
$G set "$P" audible-bell false
echo "Terminal styled (profile $UUID)."
