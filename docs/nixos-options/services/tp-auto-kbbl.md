---
title: "services.tp-auto-kbbl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tp-auto-kbbl"
license: "MIT"
options: 4
---

# services.tp-auto-kbbl

## `services.tp-auto-kbbl.enable`

Whether to enable auto toggle keyboard back-lighting on Thinkpads (and maybe other laptops) for Linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tp-auto-kbbl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tp-auto-kbbl.nix)

## `services.tp-auto-kbbl.package`

The tp-auto-kbbl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tp-auto-kbbl
```

**Declared in:** [nixos/modules/services/misc/tp-auto-kbbl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tp-auto-kbbl.nix)

## `services.tp-auto-kbbl.arguments`

List of arguments appended to `./tp-auto-kbbl --device [device] [arguments]`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/tp-auto-kbbl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tp-auto-kbbl.nix)

## `services.tp-auto-kbbl.device`

Device watched for activities.

**Type:** `string`

**Default:**

```nix
"/dev/input/event0"
```

**Declared in:** [nixos/modules/services/misc/tp-auto-kbbl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tp-auto-kbbl.nix)
