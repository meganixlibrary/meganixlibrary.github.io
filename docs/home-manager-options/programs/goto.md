---
title: "programs.goto"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/goto.html"
license: "MIT"
options: 4
---

# programs.goto

## `programs.goto.enable`

Whether to enable `goto`..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/goto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/goto.nix)

## `programs.goto.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/goto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/goto.nix)

## `programs.goto.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/goto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/goto.nix)

## `programs.goto.package`

The goto package to use.

**Type:** `package`

**Default:**

```nix
pkgs.goto
```

**Declared in:** [home-manager/modules/programs/goto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/goto.nix)
