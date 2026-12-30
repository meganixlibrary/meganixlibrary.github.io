---
title: "services.unclutter-xfixes"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.unclutter-xfixes"
license: "MIT"
options: 5
---

# services.unclutter-xfixes

## `services.unclutter-xfixes.enable`

Enable unclutter-xfixes to hide your mouse cursor when inactive.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/unclutter-xfixes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter-xfixes.nix)

## `services.unclutter-xfixes.package`

The unclutter-xfixes package to use.

**Type:** `package`

**Default:**

```nix
pkgs.unclutter-xfixes
```

**Declared in:** [nixos/modules/services/x11/unclutter-xfixes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter-xfixes.nix)

## `services.unclutter-xfixes.extraOptions`

More arguments to pass to the unclutter-xfixes command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "exclude-root"
  "ignore-scrolling"
  "fork"
]
```

**Declared in:** [nixos/modules/services/x11/unclutter-xfixes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter-xfixes.nix)

## `services.unclutter-xfixes.threshold`

Minimum number of pixels considered cursor movement.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/x11/unclutter-xfixes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter-xfixes.nix)

## `services.unclutter-xfixes.timeout`

Number of seconds before the cursor is marked inactive.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/x11/unclutter-xfixes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter-xfixes.nix)
