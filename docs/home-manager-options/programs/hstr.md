---
title: "programs.hstr"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/hstr.html"
license: "MIT"
options: 4
---

# programs.hstr

## `programs.hstr.enable`

Whether to enable Bash And Zsh shell history suggest box - easily view, navigate, search and manage your command history.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hstr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hstr.nix)

## `programs.hstr.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/hstr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hstr.nix)

## `programs.hstr.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/hstr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hstr.nix)

## `programs.hstr.package`

The hstr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hstr
```

**Declared in:** [home-manager/modules/programs/hstr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hstr.nix)
