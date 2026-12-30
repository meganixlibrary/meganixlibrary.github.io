---
title: "programs.noctalia"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/noctalia.html"
license: "MIT"
options: 6
---

# programs.noctalia

## `programs.noctalia.enable`

Whether to enable noctalia, a lightweight Wayland shell and bar.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/noctalia](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noctalia)

## `programs.noctalia.package`

The noctalia package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.noctalia
```

**Declared in:** [home-manager/modules/programs/noctalia](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noctalia)

## `programs.noctalia.checkConfig`

Validate the configuration file at build time.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/noctalia](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noctalia)

## `programs.noctalia.customPalettes`

Custom color palettes, keyed by name. Each value can be:

- A Nix attrset (converted to JSON)
- A raw JSON string
- A path to a `.json` file

See <https://docs.noctalia.dev/noctalia/theming/palette/>.

**Type:** `attribute set of (JSON value or string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/noctalia](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noctalia)

## `programs.noctalia.settings`

Default settings for noctalia, can be written as:

- A Nix attrset (converted to TOML via nixpkgs' tomlFormat)
- A raw TOML string
- A path to a `.toml` file

See <https://docs.noctalia.dev/noctalia/configuration/> for more information and examples.

Note: these settings can still be overwritten at runtime via the settings menu.

**Type:** `TOML value or string or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  shell = {
    font = "JetBrainsMono Nerd Font";
    settings_show_advanced = true;
  };

  theme = {
    mode = "dark";
    source = "builtin";
    builtin = "Catppuccin";
  };
}
```

**Declared in:** [home-manager/modules/programs/noctalia](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noctalia)

## `programs.noctalia.systemd.enable`

Whether to enable a systemd user service for noctalia.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/noctalia](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noctalia)
