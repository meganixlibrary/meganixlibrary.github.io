---
title: "services.dump1090-fa"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dump1090-fa"
license: "MIT"
options: 3
---

# services.dump1090-fa

## `services.dump1090-fa.enable`

Whether to enable dump1090-fa.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/dump1090-fa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dump1090-fa.nix)

## `services.dump1090-fa.package`

The dump1090-fa package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dump1090-fa
```

**Declared in:** [nixos/modules/services/misc/dump1090-fa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dump1090-fa.nix)

## `services.dump1090-fa.extraArgs`

Additional passed arguments

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/dump1090-fa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dump1090-fa.nix)
