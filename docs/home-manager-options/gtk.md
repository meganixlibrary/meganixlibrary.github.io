---
title: "gtk"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/gtk.html"
license: "MIT"
options: 71
---

# gtk

## `gtk.enable`

Whether to enable GTK theming and configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.colorScheme`

Default color scheme for all GTK versions

**Type:** `null or one of "dark", "light"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.cursorTheme`

Default cursor theme for all GTK versions.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.cursorTheme.package`

Package providing the cursor theme. This package will be installed to your profile. If `null` then the cursor theme is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.vanilla-dmz
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.cursorTheme.name`

The name of the cursor theme within the package.

**Type:** `string`

**Example:**

```nix
"Vanilla-DMZ"
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.cursorTheme.size`

The size of the cursor.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
16
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.font`

Default font for all GTK versions.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.font.package`

Package providing the font. This package will be installed to your profile. If `null` then the font is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.dejavu_fonts
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.font.name`

The family name of the font within the package.

**Type:** `string`

**Example:**

```nix
"DejaVu Sans"
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.font.size`

The size of the font.

**Type:** `null or signed integer or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
"8"
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.gtk2.enable`

Whether to enable GTK 2 configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.configLocation`

The location of the GTK 2 configuration file.

**Type:** `absolute path`

**Default:**

```nix
if config.home.preferXdgDirectories then
  "${config.xdg.configHome}/gtk-2.0/gtkrc"
else
  "${config.home.homeDirectory}/.gtkrc-2.0";
```

**Example:**

```nix
"${config.xdg.configHome}/gtk-2.0/gtkrc"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.cursorTheme`

Cursor theme for GTK 2 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.cursorTheme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.cursorTheme.package`

Package providing the cursor theme. This package will be installed to your profile. If `null` then the cursor theme is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.vanilla-dmz
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.cursorTheme.name`

The name of the cursor theme within the package.

**Type:** `string`

**Example:**

```nix
"Vanilla-DMZ"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.cursorTheme.size`

The size of the cursor.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
16
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.extraConfig`

Extra lines to add to `~/.gtkrc-2.0`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"gtk-can-change-accels = 1"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.font`

Font for GTK 2 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.font
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.font.package`

Package providing the font. This package will be installed to your profile. If `null` then the font is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.dejavu_fonts
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.font.name`

The family name of the font within the package.

**Type:** `string`

**Example:**

```nix
"DejaVu Sans"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.font.size`

The size of the font.

**Type:** `null or signed integer or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
"8"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.force`

Whether to enable GTK 2 config force overwrite without creating a backup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.iconTheme`

Icon theme for GTK 2 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.iconTheme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.iconTheme.package`

Package providing the icon theme. This package will be installed to your profile. If `null` then the icon theme is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.iconTheme.name`

The name of the icon theme within the package.

**Type:** `string`

**Example:**

```nix
"Adwaita"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.theme`

Theme for GTK 2 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.theme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.theme.package`

Package providing the theme. This package will be installed to your profile. If `null` then the theme is assumed to already be available in your profile.

For the theme to apply to GTK 4, this option is mandatory.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.gnome-themes-extra
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk2.theme.name`

The name of the theme within the package.

**Type:** `string`

**Example:**

```nix
"Adwaita"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk2.nix)

## `gtk.gtk3.enable`

Whether to enable GTK 3 configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.bookmarks`

File browser bookmarks.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "file:///home/jane/Documents"
]
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.colorScheme`

Color scheme for GTK 3 applications.

**Type:** `null or one of "dark", "light"`

**Default:**

```nix
config.gtk.colorScheme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.cursorTheme`

Cursor theme for GTK 3 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.cursorTheme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.cursorTheme.package`

Package providing the cursor theme. This package will be installed to your profile. If `null` then the cursor theme is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.vanilla-dmz
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.cursorTheme.name`

The name of the cursor theme within the package.

**Type:** `string`

**Example:**

```nix
"Vanilla-DMZ"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.cursorTheme.size`

The size of the cursor.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
16
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.extraConfig`

Extra settings for `$XDG_CONFIG_HOME/gtk-3.0/settings.ini`.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gtk-cursor-blink = false;
  gtk-recent-files-limit = 20;
}
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.extraCss`

Extra CSS for `$XDG_CONFIG_HOME/gtk-3.0/gtk.css`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.font`

Font for GTK 3 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.font
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.font.package`

Package providing the font. This package will be installed to your profile. If `null` then the font is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.dejavu_fonts
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.font.name`

The family name of the font within the package.

**Type:** `string`

**Example:**

```nix
"DejaVu Sans"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.font.size`

The size of the font.

**Type:** `null or signed integer or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
"8"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.iconTheme`

Icon theme for GTK 3 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.iconTheme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.iconTheme.package`

Package providing the icon theme. This package will be installed to your profile. If `null` then the icon theme is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.iconTheme.name`

The name of the icon theme within the package.

**Type:** `string`

**Example:**

```nix
"Adwaita"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.theme`

Theme for GTK 3 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.theme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.theme.package`

Package providing the theme. This package will be installed to your profile. If `null` then the theme is assumed to already be available in your profile.

For the theme to apply to GTK 4, this option is mandatory.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.gnome-themes-extra
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk3.theme.name`

The name of the theme within the package.

**Type:** `string`

**Example:**

```nix
"Adwaita"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk3.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk3.nix)

## `gtk.gtk4.enable`

Whether to enable GTK 4 configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.colorScheme`

Color scheme for GTK 4 applications.

**Type:** `null or one of "dark", "light"`

**Default:**

```nix
config.gtk.colorScheme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.cursorTheme`

Cursor theme for GTK 4 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.cursorTheme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.cursorTheme.package`

Package providing the cursor theme. This package will be installed to your profile. If `null` then the cursor theme is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.vanilla-dmz
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.cursorTheme.name`

The name of the cursor theme within the package.

**Type:** `string`

**Example:**

```nix
"Vanilla-DMZ"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.cursorTheme.size`

The size of the cursor.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
16
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.extraConfig`

Extra settings for `$XDG_CONFIG_HOME/gtk-4.0/settings.ini`.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gtk-cursor-blink = false;
  gtk-recent-files-limit = 20;
}
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.extraCss`

Extra CSS for `$XDG_CONFIG_HOME/gtk-4.0/gtk.css`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.font`

Font for GTK 4 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.font
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.font.package`

Package providing the font. This package will be installed to your profile. If `null` then the font is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.dejavu_fonts
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.font.name`

The family name of the font within the package.

**Type:** `string`

**Example:**

```nix
"DejaVu Sans"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.font.size`

The size of the font.

**Type:** `null or signed integer or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
"8"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.iconTheme`

Icon theme for GTK 4 applications.

**Type:** `null or (submodule)`

**Default:**

```nix
config.gtk.iconTheme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.iconTheme.package`

Package providing the icon theme. This package will be installed to your profile. If `null` then the icon theme is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.iconTheme.name`

The name of the icon theme within the package.

**Type:** `string`

**Example:**

```nix
"Adwaita"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.theme`

Theme for GTK 4 applications.

Warning: This is not officially supported and applied using a workaround. It may cause issues with some apps.

For context, see [Please don’t theme our apps](https://stopthemingmy.app/) and [Restyling apps at scale](https://blogs.gnome.org/tbernard/2018/10/15/restyling-apps-at-scale/).

**Type:** `null or (submodule)`

**Default:**

```nix
if lib.versionAtLeast config.home.stateVersion "26.05" then null else config.gtk.theme
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.theme.package`

Package providing the theme. This package will be installed to your profile. If `null` then the theme is assumed to already be available in your profile.

For the theme to apply to GTK 4, this option is mandatory.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.gnome-themes-extra
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.gtk4.theme.name`

The name of the theme within the package.

**Type:** `string`

**Example:**

```nix
"Adwaita"
```

**Declared in:** [home-manager/modules/misc/gtk/gtk4.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk/gtk4.nix)

## `gtk.iconTheme`

Default icon theme for all GTK versions.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.iconTheme.package`

Package providing the icon theme. This package will be installed to your profile. If `null` then the icon theme is assumed to already be available in your profile.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.adwaita-icon-theme
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.iconTheme.name`

The name of the icon theme within the package.

**Type:** `string`

**Example:**

```nix
"Adwaita"
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.theme`

Default theme for GTK 2/3.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.theme.package`

Package providing the theme. This package will be installed to your profile. If `null` then the theme is assumed to already be available in your profile.

For the theme to apply to GTK 4, this option is mandatory.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.gnome.gnome-themes-extra
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)

## `gtk.theme.name`

The name of the theme within the package.

**Type:** `string`

**Example:**

```nix
"Adwaita"
```

**Declared in:** [home-manager/modules/misc/gtk](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/gtk)
