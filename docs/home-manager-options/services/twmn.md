---
title: "services.twmn"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/twmn.html"
license: "MIT"
options: 3
---

# services.twmn

## `services.twmn.enable`

Whether to enable twmn, a tiling window manager notification daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/twmn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/twmn.nix)

## `services.twmn.settings`

Configuration for twmnd in INI format. See <https://github.com/sboli/twmn/blob/master/README.md> for available settings. Generated files include `main.port = 9797` unless configured explicitly, because TWMN requires it in a managed file.

No configuration file is generated when settings are empty. Deprecated options retain the historical defaults that disable always-on-top and bouncing and set the outgoing animation curve to 38. Forcing the whole settings value suppresses these legacy GUI defaults; forcing a section does not suppress omitted defaults. Settings-only configurations use TWMN's defaults for omitted keys. Use signed strings such as `"+20"` for offsets, `-1` for unlimited `gui.max_length`, and an empty string for an unset screen or icon.

The deprecated `extraConfig` option remains a final override, including over forced settings. Move its values into settings and resolve any duplicate definitions when migrating.

Aliases expose final settings values, not omitted native defaults. Reading legacy aliases to derive other settings can cause infinite recursion. Use shared local bindings for related values instead.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gui = {
    background_color = "#000000";
    font_size = 16;
    offset_x = "+20";
  };
  main = {
    duration = 5000;
  };
}
```

**Declared in:** [home-manager/modules/services/twmn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/twmn.nix)

## `services.twmn.text.font.package`

The font package to use. Package providing the notification font.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.dejavu_fonts
```

**Declared in:** [home-manager/modules/services/twmn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/twmn.nix)
