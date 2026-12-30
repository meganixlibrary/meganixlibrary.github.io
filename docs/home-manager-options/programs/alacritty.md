---
title: "programs.alacritty"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/alacritty.html"
license: "MIT"
options: 5
---

# programs.alacritty

## `programs.alacritty.enable`

Whether to enable Alacritty.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/alacritty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alacritty.nix)

## `programs.alacritty.package`

The alacritty package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.alacritty
```

**Declared in:** [home-manager/modules/programs/alacritty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alacritty.nix)

## `programs.alacritty.settings`

Configuration written to `$XDG_CONFIG_HOME/alacritty/alacritty.toml`. See <https://github.com/alacritty/alacritty/tree/master#configuration> for more info.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  keyboard = {
    bindings = [
      {
        chars = "\\u000c";
        key = "K";
        mods = "Control";
      }
    ];
  };
  window = {
    dimensions = {
      columns = 200;
      lines = 3;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/alacritty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alacritty.nix)

## `programs.alacritty.theme`

A theme from the [alacritty-theme](https://github.com/alacritty/alacritty-theme) repository to import in the configuration. See <https://github.com/alacritty/alacritty-theme/tree/master/themes> for a list of available themes. If you would like to import your own theme, use `programs.alacritty.settings.general.import` or `programs.alacritty.settings.colors` directly.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"solarized_dark"
```

**Declared in:** [home-manager/modules/programs/alacritty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alacritty.nix)

## `programs.alacritty.themePackage`

The alacritty-theme package to use.

**Type:** `package`

**Default:**

```nix
pkgs.alacritty-theme
```

**Declared in:** [home-manager/modules/programs/alacritty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alacritty.nix)
