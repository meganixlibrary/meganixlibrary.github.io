---
title: "programs.nix-your-shell"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nix-your-shell.html"
license: "MIT"
options: 7
---

# programs.nix-your-shell

## `programs.nix-your-shell.enable`

Whether to enable `nix-your-shell`, a wrapper for `nix develop` or `nix-shell` to retain the same shell inside the new environment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nix-your-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-your-shell.nix)

## `programs.nix-your-shell.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/nix-your-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-your-shell.nix)

## `programs.nix-your-shell.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/nix-your-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-your-shell.nix)

## `programs.nix-your-shell.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/nix-your-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-your-shell.nix)

## `programs.nix-your-shell.package`

The nix-your-shell package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nix-your-shell
```

**Declared in:** [home-manager/modules/programs/nix-your-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-your-shell.nix)

## `programs.nix-your-shell.nix-output-monitor.enable`

Whether to enable [nix-output-monitor](https://github.com/maralorn/nix-output-monitor). Pipe your nix-build output through the nix-output-monitor a.k.a nom to get additional information while building .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nix-your-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-your-shell.nix)

## `programs.nix-your-shell.nix-output-monitor.package`

The nix-output-monitor package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nix-output-monitor
```

**Declared in:** [home-manager/modules/programs/nix-your-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-your-shell.nix)
