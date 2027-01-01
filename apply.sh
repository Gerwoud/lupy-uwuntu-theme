#!/usr/bin/env bash
# Apply the PixelBoy look. Re-run after installing new apps to pixelate their icons too.
set -e
cd "$(dirname "$0")"
STATE=~/.local/state/lupy-uwuntu; mkdir -p "$STATE"

# first run: remember your current look so revert.sh can restore it
if [ ! -f "$STATE/original-settings.txt" ]; then
  for k in "org.gnome.desktop.interface icon-theme" "org.gnome.desktop.interface gtk-theme" \
           "org.gnome.desktop.interface color-scheme" "org.gnome.desktop.interface font-name" \
           "org.gnome.desktop.interface document-font-name" "org.gnome.desktop.interface cursor-theme" \
           "org.gnome.desktop.wm.preferences titlebar-font" "org.gnome.desktop.background picture-uri" \
           "org.gnome.desktop.background picture-uri-dark" \
           "org.gnome.shell.extensions.dash-to-dock custom-background-color" \
           "org.gnome.shell.extensions.dash-to-dock background-color" \
           "org.gnome.shell.extensions.dash-to-dock background-opacity" \
           "org.gnome.shell.extensions.dash-to-dock running-indicator-style" \
           "org.gnome.shell.extensions.dash-to-dock transparency-mode" \
           "org.gnome.shell.extensions.dash-to-dock dash-max-icon-size"; do
    echo "$k $(/usr/bin/gsettings get $k)"
  done > "$STATE/original-settings.txt"
fi

# pixel fonts (open licence, from Google Fonts)
F=~/.local/share/fonts/pixelboy; mkdir -p "$F"
[ -f "$F/PixelifySans.ttf" ] || curl -sfL -o "$F/PixelifySans.ttf" 'https://github.com/google/fonts/raw/main/ofl/pixelifysans/PixelifySans%5Bwght%5D.ttf'
[ -f "$F/VT323-Regular.ttf" ] || curl -sfL -o "$F/VT323-Regular.ttf" 'https://github.com/google/fonts/raw/main/ofl/vt323/VT323-Regular.ttf'
/usr/bin/fc-cache -f "$F" >/dev/null

/usr/bin/python3 icons/make_icons.py
[ -f ~/.local/share/backgrounds/pixelboy.png ] || /usr/bin/python3 wallpapers/dusk.py

mkdir -p ~/.config/gtk-3.0 ~/.config/gtk-4.0
for v in 3 4; do
  t=~/.config/gtk-$v.0/gtk.css
  if [ -e "$t" ] && [ ! -L "$t" ]; then mv "$t" "$t.before-pixelboy"; fi
  ln -sfn "$PWD/gtk/gtk$v.css" "$t"
done

I=org.gnome.desktop.interface D=org.gnome.shell.extensions.dash-to-dock
/usr/bin/gsettings set $I icon-theme 'PixelBoy'
/usr/bin/gsettings set $I gtk-theme 'Yaru'
/usr/bin/gsettings set $I color-scheme 'default'
/usr/bin/gsettings set $I font-name 'Pixelify Sans 11'
/usr/bin/gsettings set $I document-font-name 'Pixelify Sans 11'
/usr/bin/gsettings set org.gnome.desktop.wm.preferences titlebar-font 'Pixelify Sans Bold 11'
# your own wallpaper wins if present (~/.local/share/backgrounds/pixelboy-custom.png)
WPF=~/.local/share/backgrounds/pixelboy-custom.png
[ -f "$WPF" ] || WPF=~/.local/share/backgrounds/pixelboy.png
WP="file://$WPF"
/usr/bin/gsettings set org.gnome.desktop.background picture-uri "$WP"
/usr/bin/gsettings set org.gnome.desktop.background picture-uri-dark "$WP"
/usr/bin/gsettings set org.gnome.desktop.background picture-options 'zoom'
/usr/bin/gsettings set $D custom-background-color true
/usr/bin/gsettings set $D background-color '#1d2b53'
/usr/bin/gsettings set $D transparency-mode 'FIXED'
/usr/bin/gsettings set $D background-opacity 1.0
/usr/bin/gsettings set $D running-indicator-style 'SQUARES'
/usr/bin/gsettings set $D dash-max-icon-size 64   # 2x the 32px art = crisp pixels
/usr/bin/gsettings set $D custom-theme-customize-running-dots true
/usr/bin/gsettings set $D custom-theme-running-dots-color '#fff1e8'
/usr/bin/gsettings set $D custom-theme-running-dots-border-color '#000000'
/usr/bin/gsettings set $D custom-theme-running-dots-border-width 1
# shell extension (top bar, menus, dock styling)
EXT=~/.local/share/gnome-shell/extensions/pixelboy-shell@local
mkdir -p "$EXT" && cp shell/* "$EXT/"
cur=$(/usr/bin/gsettings get org.gnome.shell enabled-extensions)
case "$cur" in *pixelboy-shell@local*) ;; *)
  /usr/bin/gsettings set org.gnome.shell enabled-extensions "$(/usr/bin/python3 -c "import ast,sys;l=ast.literal_eval(sys.argv[1].replace('@as ',''));l.append('pixelboy-shell@local');print(l)" "$cur")";;
esac
/usr/bin/gnome-extensions enable pixelboy-shell@local 2>/dev/null || true
bash terminal/terminal.sh >/dev/null
echo "PixelBoy applied. Close and reopen apps to see the new colours."
