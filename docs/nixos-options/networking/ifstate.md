---
title: "networking.ifstate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.ifstate"
license: "MIT"
options: 3
---

# networking.ifstate

## `networking.ifstate.enable`

Whether to enable networking using IfState.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ifstate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ifstate.nix)

## `networking.ifstate.package`

The ifstate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ifstate
```

**Declared in:** [nixos/modules/services/networking/ifstate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ifstate.nix)

## `networking.ifstate.settings`

Content of IfState's configuration file. See <https://ifstate.net/2.2/schema/> for details.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/ifstate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ifstate.nix)
