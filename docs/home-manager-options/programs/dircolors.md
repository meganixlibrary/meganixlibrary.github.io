---
title: "programs.dircolors"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/dircolors.html"
license: "MIT"
options: 8
---

# programs.dircolors

## `programs.dircolors.enable`

Whether to manage `.dir_colors` and set `LS_COLORS`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/dircolors.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dircolors.nix)

## `programs.dircolors.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/dircolors.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dircolors.nix)

## `programs.dircolors.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/dircolors.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dircolors.nix)

## `programs.dircolors.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/dircolors.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dircolors.nix)

## `programs.dircolors.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/dircolors.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dircolors.nix)

## `programs.dircolors.package`

The dircolors package to use.

**Type:** `package`

**Default:**

```nix
pkgs.coreutils
```

**Declared in:** [home-manager/modules/programs/dircolors.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dircolors.nix)

## `programs.dircolors.extraConfig`

Extra lines added to `.dir_colors` file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/dircolors.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dircolors.nix)

## `programs.dircolors.settings`

Options to add to `.dir_colors` file. See `dircolors --print-database` for options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ".csh" = "01;32";
  ".sh" = "01;32";
  OTHER_WRITABLE = "30;46";
}
```

**Declared in:** [home-manager/modules/programs/dircolors.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dircolors.nix)
