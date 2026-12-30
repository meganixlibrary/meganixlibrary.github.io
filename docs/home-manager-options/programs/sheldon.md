---
title: "programs.sheldon"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sheldon.html"
license: "MIT"
options: 6
---

# programs.sheldon

## `programs.sheldon.enable`

Whether to enable sheldon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sheldon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sheldon.nix)

## `programs.sheldon.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/sheldon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sheldon.nix)

## `programs.sheldon.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/sheldon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sheldon.nix)

## `programs.sheldon.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/sheldon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sheldon.nix)

## `programs.sheldon.package`

The sheldon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sheldon
```

**Declared in:** [home-manager/modules/programs/sheldon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sheldon.nix)

## `programs.sheldon.settings`

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/sheldon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sheldon.nix)
