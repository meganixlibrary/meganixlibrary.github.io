---
title: "programs.fresh-editor"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/fresh-editor.html"
license: "MIT"
options: 6
---

# programs.fresh-editor

## `programs.fresh-editor.enable`

Whether to enable fresh-editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fresh-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fresh-editor.nix)

## `programs.fresh-editor.package`

The fresh-editor package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.fresh-editor
```

**Declared in:** [home-manager/modules/programs/fresh-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fresh-editor.nix)

## `programs.fresh-editor.defaultEditor`

Whether to configure `fresh` as the default editor using the `EDITOR` and `VISUAL` environment variables.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fresh-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fresh-editor.nix)

## `programs.fresh-editor.extraPackages`

Extra package to add to fresh

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.rust-analyzer ]
```

**Declared in:** [home-manager/modules/programs/fresh-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fresh-editor.nix)

## `programs.fresh-editor.mutableSettings`

Whether to put declarative settings in Fresh's platform configuration file, leaving `fresh/config.json` writable by Fresh. Declarative settings override the same keys in the user file. Project and session settings take precedence over the declarative settings.

The declarative file is `$XDG_CONFIG_HOME/fresh/config_linux.json` on Linux and `~/.config/fresh/config_macos.json` on macOS. Fresh ignores `XDG_CONFIG_HOME` on macOS.

Before disabling this option while [`programs.fresh-editor.settings`](#programsfresh-editorsettings) is non-empty, remove or back up the Fresh-owned `fresh/config.json`. Home Manager otherwise treats it as a file collision.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fresh-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fresh-editor.nix)

## `programs.fresh-editor.settings`

Configuration settings for fresh-editor. Find more configuration options in the user guide at: <https://getfresh.dev/docs/configuration/>

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  editor = {
    line_numbers = true;
    tab_size = 4;
  };
  theme = "dark";
  version = 1;
}
```

**Declared in:** [home-manager/modules/programs/fresh-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fresh-editor.nix)
