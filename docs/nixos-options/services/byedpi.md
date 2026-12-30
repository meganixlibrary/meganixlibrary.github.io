---
title: "services.byedpi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.byedpi"
license: "MIT"
options: 3
---

# services.byedpi

## `services.byedpi.enable`

Whether to enable the ByeDPI service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/byedpi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/byedpi.nix)

## `services.byedpi.package`

The byedpi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.byedpi
```

**Declared in:** [nixos/modules/services/networking/byedpi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/byedpi.nix)

## `services.byedpi.extraArgs`

Extra command line arguments.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--split"
  "1"
  "--disorder"
  "3+s"
  "--mod-http=h,d"
  "--auto=torst"
  "--tlsrec"
  "1+s"
]
```

**Declared in:** [nixos/modules/services/networking/byedpi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/byedpi.nix)
