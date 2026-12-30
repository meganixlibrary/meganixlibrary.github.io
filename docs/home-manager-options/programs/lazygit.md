---
title: "programs.lazygit"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/lazygit.html"
license: "MIT"
options: 8
---

# programs.lazygit

## `programs.lazygit.enable`

Whether to enable lazygit, a simple terminal UI for git commands.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lazygit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazygit.nix)

## `programs.lazygit.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lazygit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazygit.nix)

## `programs.lazygit.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lazygit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazygit.nix)

## `programs.lazygit.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lazygit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazygit.nix)

## `programs.lazygit.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lazygit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazygit.nix)

## `programs.lazygit.package`

The lazygit package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.lazygit
```

**Declared in:** [home-manager/modules/programs/lazygit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazygit.nix)

## `programs.lazygit.settings`

Configuration written to `$XDG_CONFIG_HOME/lazygit/config.yml` on Linux or on Darwin if [`xdg.enable`](../xdg.md#xdgenable) is set, otherwise `~/Library/Application Support/lazygit/config.yml`. See <https://github.com/jesseduffield/lazygit/blob/master/docs/Config.md> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gui = {
    theme = {
      activeBorderColor = [
        "blue"
        "bold"
      ];
      inactiveBorderColor = [
        "black"
      ];
      lightTheme = true;
      selectedLineBgColor = [
        "default"
      ];
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/lazygit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazygit.nix)

## `programs.lazygit.shellWrapperName`

Name of the shell wrapper to be called.

**Type:** `string`

**Default:**

```nix
"lg"
```

**Example:**

```nix
"lg"
```

**Declared in:** [home-manager/modules/programs/lazygit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazygit.nix)
