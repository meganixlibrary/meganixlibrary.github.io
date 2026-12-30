---
title: "hardware.apple"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.apple"
license: "MIT"
options: 3
---

# hardware.apple

## `hardware.apple.touchBar.enable`

Whether to enable support for the Touch Bar on some Apple laptops using tiny-dfr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/apple-touchbar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/apple-touchbar.nix)

## `hardware.apple.touchBar.package`

The tiny-dfr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tiny-dfr
```

**Declared in:** [nixos/modules/hardware/apple-touchbar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/apple-touchbar.nix)

## `hardware.apple.touchBar.settings`

Configuration for tiny-dfr. See [example configuration](https://github.com/WhatAmISupposedToPutHere/tiny-dfr/blob/master/share/tiny-dfr/config.toml) for available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MediaLayerDefault = true;
  ShowButtonOutlines = false;
  EnablePixelShift = true;
}
```

**Declared in:** [nixos/modules/hardware/apple-touchbar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/apple-touchbar.nix)
