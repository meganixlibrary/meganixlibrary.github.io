---
title: "programs.kiro-cli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/kiro-cli.html"
license: "MIT"
options: 4
---

# programs.kiro-cli

## `programs.kiro-cli.enable`

Whether to enable kiro-cli, the command-line interface for Kiro.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kiro-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro-cli.nix)

## `programs.kiro-cli.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kiro-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro-cli.nix)

## `programs.kiro-cli.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kiro-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro-cli.nix)

## `programs.kiro-cli.package`

The kiro-cli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kiro-cli
```

**Declared in:** [home-manager/modules/programs/kiro-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kiro-cli.nix)
