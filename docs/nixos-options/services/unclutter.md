---
title: "services.unclutter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.unclutter"
license: "MIT"
options: 7
---

# services.unclutter

## `services.unclutter.enable`

Enable unclutter to hide your mouse cursor when inactive

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/unclutter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter.nix)

## `services.unclutter.package`

The unclutter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.unclutter
```

**Declared in:** [nixos/modules/services/x11/unclutter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter.nix)

## `services.unclutter.excluded`

Names of windows where unclutter should not apply

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  ""
]
```

**Declared in:** [nixos/modules/services/x11/unclutter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter.nix)

## `services.unclutter.extraOptions`

More arguments to pass to the unclutter command

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "noevent"
  "grab"
]
```

**Declared in:** [nixos/modules/services/x11/unclutter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter.nix)

## `services.unclutter.keystroke`

Wait for a keystroke before hiding the cursor

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/unclutter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter.nix)

## `services.unclutter.threshold`

Minimum number of pixels considered cursor movement

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/x11/unclutter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter.nix)

## `services.unclutter.timeout`

Number of seconds before the cursor is marked inactive

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/x11/unclutter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/unclutter.nix)
