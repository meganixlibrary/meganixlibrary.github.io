---
title: "services.watt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.watt"
license: "MIT"
options: 4
---

# services.watt

## `services.watt.enable`

Whether to enable automatic CPU speed & power optimizer for Linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/watt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/watt.nix)

## `services.watt.package`

The watt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.watt
```

**Declared in:** [nixos/modules/services/hardware/watt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/watt.nix)

## `services.watt.extraFlags`

Extra flags passed to the Watt command in the service definition.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-q"
]
```

**Declared in:** [nixos/modules/services/hardware/watt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/watt.nix)

## `services.watt.settings`

Configuration for Watt. Options at https://github.com/notaShelf/watt

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/watt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/watt.nix)
