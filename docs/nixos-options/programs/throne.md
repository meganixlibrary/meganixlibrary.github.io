---
title: "programs.throne"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.throne"
license: "MIT"
options: 4
---

# programs.throne

## `programs.throne.enable`

Whether to enable Throne, a GUI proxy configuration manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/throne.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/throne.nix)

## `programs.throne.package`

The throne package to use.

**Type:** `package`

**Default:**

```nix
pkgs.throne
```

**Declared in:** [nixos/modules/programs/throne.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/throne.nix)

## `programs.throne.tunMode.enable`

Whether to enable TUN mode of Throne.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/throne.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/throne.nix)

## `programs.throne.tunMode.setuid`

Whether to enable setting suid bit for ThroneCore to run as root, which is less secure than default setcap method but closer to upstream assumptions. Enable this if you find the default setcap method configured in this module doesn't work for you .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/throne.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/throne.nix)
