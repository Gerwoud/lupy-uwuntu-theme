#!/usr/bin/env bash
# Undo PixelBoy: restore the settings saved by apply.sh and remove generated files.
cd "$(dirname "$0")"
STATE=~/.local/state/lupy-uwuntu
while read -r schema key value; do
  /usr/bin/gsettings set "$schema" "$key" "$value"
done < "$STATE/original-settings.txt"
/usr/bin/gsettings reset org.gnome.desktop.background picture-options

for v in 3 4; do
  t=~/.config/gtk-$v.0/gtk.css
  [ -L "$t" ] && rm "$t"
  [ -e "$t.before-pixelboy" ] && mv "$t.before-pixelboy" "$t"
done

if [ -f "$STATE/desktop-overrides.json" ]; then
  /usr/bin/python3 -c "import json,sys;print('\n'.join(json.load(open(sys.argv[1]))))" "$STATE/desktop-overrides.json" |
    while read -r f; do [ -n "$f" ] && rm -f ~/.local/share/applications/"$f"; done
  rm "$STATE/desktop-overrides.json"
fi
/usr/bin/update-desktop-database ~/.local/share/applications 2>/dev/null
rm -rf ~/.local/share/icons/PixelBoy
/usr/bin/gnome-extensions disable pixelboy-shell@local 2>/dev/null
/usr/bin/gsettings set org.gnome.shell enabled-extensions "$(/usr/bin/python3 -c "import ast,sys;l=ast.literal_eval(sys.argv[1].replace('@as ',''));print([e for e in l if e!='pixelboy-shell@local'])" "$(/usr/bin/gsettings get org.gnome.shell enabled-extensions)")"
rm -rf ~/.local/share/gnome-shell/extensions/pixelboy-shell@local
bash terminal/terminal.sh --revert
echo "Reverted. (Font and wallpaper files are left in ~/.local/share; delete them if you like.)"
