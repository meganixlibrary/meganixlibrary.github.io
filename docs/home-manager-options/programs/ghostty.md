---
title: "programs.ghostty"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ghostty.html"
license: "MIT"
options: 12
---

# programs.ghostty

## `programs.ghostty.enable`

Whether to enable Ghostty.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.enableBashIntegration`

Whether to enable Bash integration.

This ensures that shell integration works in more scenarios, such as switching shells within Ghostty. But it is not needed to have shell integration.

See <https://ghostty.org/docs/features/shell-integration#manual-shell-integration-setup> for more information.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.enableFishIntegration`

Whether to enable Fish integration.

This ensures that shell integration works in more scenarios, such as switching shells within Ghostty. But it is not needed to have shell integration.

See <https://ghostty.org/docs/features/shell-integration#manual-shell-integration-setup> for more information.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.enableZshIntegration`

Whether to enable Zsh integration.

This ensures that shell integration works in more scenarios, such as switching shells within Ghostty. But it is not needed to have shell integration.

See <https://ghostty.org/docs/features/shell-integration#manual-shell-integration-setup> for more information.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.package`

The ghostty package to use. Set programs.ghostty.package to null on platforms where ghostty is not available or marked broken

**Type:** `null or package`

**Default:**

```nix
pkgs.ghostty
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.clearDefaultKeybinds`

Whether to clear default keybinds.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.installBatSyntax`

Whether to enable installation of Ghostty configuration syntax for bat.

**Type:** `boolean`

**Default:**

`true` if programs.ghostty.package is not null

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.installVimSyntax`

Whether to enable installation of Ghostty configuration syntax for Vim.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.settings`

Configuration written to `$XDG_CONFIG_HOME/ghostty/config`.

See <https://ghostty.org/docs/config/reference> for more information.

**Type:** `attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  font-size = 10;
  keybind = [
    "ctrl+h=goto_split:left"
    "ctrl+l=goto_split:right"
  ];
  theme = "catppuccin-mocha";
}
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.systemd`

Configuration for Ghostty's systemd integration. This enables additional speed and features.

See <https://ghostty.org/docs/linux/systemd> for more information.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.systemd.enable`

Whether to enable the Ghostty systemd user service.

**Type:** `boolean`

**Default:**

`true` on Linux, `false` otherwise

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)

## `programs.ghostty.themes`

Custom themes written to `$XDG_CONFIG_HOME/ghostty/themes`.

See <https://ghostty.org/docs/features/theme#authoring-a-custom-theme> for more information.

**Type:** `attribute set of attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  catppuccin-mocha = {
    background = "1e1e2e";
    cursor-color = "f5e0dc";
    foreground = "cdd6f4";
    palette = [
      "0=#45475a"
      "1=#f38ba8"
      "2=#a6e3a1"
      "3=#f9e2af"
      "4=#89b4fa"
      "5=#f5c2e7"
      "6=#94e2d5"
      "7=#bac2de"
      "8=#585b70"
      "9=#f38ba8"
      "10=#a6e3a1"
      "11=#f9e2af"
      "12=#89b4fa"
      "13=#f5c2e7"
      "14=#94e2d5"
      "15=#a6adc8"
    ];
    selection-background = "353749";
    selection-foreground = "cdd6f4";
  };
}
```

**Declared in:** [home-manager/modules/programs/ghostty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ghostty.nix)
