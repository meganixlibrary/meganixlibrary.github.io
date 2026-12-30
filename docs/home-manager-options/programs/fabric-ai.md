---
title: "programs.fabric-ai"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/fabric-ai.html"
license: "MIT"
options: 6
---

# programs.fabric-ai

## `programs.fabric-ai.enable`

Whether to enable Fabric AI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fabric-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fabric-ai.nix)

## `programs.fabric-ai.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fabric-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fabric-ai.nix)

## `programs.fabric-ai.enablePatternsAliases`

Whether to enable aliases for all Fabric's patterns.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fabric-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fabric-ai.nix)

## `programs.fabric-ai.enableYtAlias`

Whether to enable Fabric's `yt` alias.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fabric-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fabric-ai.nix)

## `programs.fabric-ai.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fabric-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fabric-ai.nix)

## `programs.fabric-ai.package`

The fabric-ai package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.fabric-ai
```

**Declared in:** [home-manager/modules/programs/fabric-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fabric-ai.nix)
