---
title: "programs.qgroundcontrol"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.qgroundcontrol"
license: "MIT"
options: 3
---

# programs.qgroundcontrol

## `programs.qgroundcontrol.enable`

Whether to enable qgroundcontrol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/qgroundcontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/qgroundcontrol.nix)

## `programs.qgroundcontrol.package`

The qgroundcontrol package to use.

**Type:** `package`

**Default:**

```nix
pkgs.qgroundcontrol
```

**Declared in:** [nixos/modules/programs/qgroundcontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/qgroundcontrol.nix)

## `programs.qgroundcontrol.blacklistModemManagerFromTTYUSB`

Disallow ModemManager from interfering with serial connections that QGroundControl might use.

Note that if you use a modem that's connected via USB, you might want to disable this option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/qgroundcontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/qgroundcontrol.nix)
