---
title: "services.phylactery"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.phylactery"
license: "MIT"
options: 5
---

# services.phylactery

## `services.phylactery.enable`

Whether to enable Phylactery server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/phylactery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/phylactery.nix)

## `services.phylactery.package`

The phylactery package to use.

**Type:** `package`

**Default:**

```nix
pkgs.phylactery
```

**Declared in:** [nixos/modules/services/web-apps/phylactery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/phylactery.nix)

## `services.phylactery.host`

Listen host for Phylactery

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/phylactery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/phylactery.nix)

## `services.phylactery.library`

Path to CBZ library

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/phylactery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/phylactery.nix)

## `services.phylactery.port`

Listen port for Phylactery

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/web-apps/phylactery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/phylactery.nix)
