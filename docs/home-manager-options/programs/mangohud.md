---
title: "programs.mangohud"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mangohud.html"
license: "MIT"
options: 5
---

# programs.mangohud

## `programs.mangohud.enable`

Whether to enable Mangohud.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mangohud.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mangohud.nix)

## `programs.mangohud.enableSessionWide`

Sets environment variables so that MangoHud is started on any application that supports it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mangohud.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mangohud.nix)

## `programs.mangohud.package`

The mangohud package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mangohud
```

**Declared in:** [home-manager/modules/programs/mangohud.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mangohud.nix)

## `programs.mangohud.settings`

Configuration written to `$XDG_CONFIG_HOME/MangoHud/MangoHud.conf`. See <https://github.com/flightlessmango/MangoHud/blob/master/data/MangoHud.conf> for the default configuration.

**Type:** `attribute set of (boolean or signed integer or floating point number or string or absolute path or list of (signed integer or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  output_folder = ~/Documents/mangohud/;
  full = true;
}
```

**Declared in:** [home-manager/modules/programs/mangohud.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mangohud.nix)

## `programs.mangohud.settingsPerApplication`

Sets MangoHud settings per application. Configuration written to `$XDG_CONFIG_HOME/MangoHud/{application_name}.conf`. See <https://github.com/flightlessmango/MangoHud/blob/master/data/MangoHud.conf> for the default configuration.

**Type:** `attribute set of attribute set of (boolean or signed integer or floating point number or string or absolute path or list of (signed integer or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mpv = {
    no_display = true;
  };
}
```

**Declared in:** [home-manager/modules/programs/mangohud.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mangohud.nix)
