---
title: "services.iptsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.iptsd"
license: "MIT"
options: 5
---

# services.iptsd

## `services.iptsd.enable`

Whether to enable the userspace daemon for Intel Precise Touch & Stylus.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/iptsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/iptsd.nix)

## `services.iptsd.config`

Configuration for IPTSD. See the [reference configuration](https://github.com/linux-surface/iptsd/blob/master/etc/iptsd.conf) for available options and defaults.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/iptsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/iptsd.nix)

## `services.iptsd.config.Stylus.Disable`

Disables the stylus. No stylus data will be processed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/iptsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/iptsd.nix)

## `services.iptsd.config.Touchscreen.DisableOnPalm`

Ignore all touchscreen inputs if a palm was registered on the display.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/iptsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/iptsd.nix)

## `services.iptsd.config.Touchscreen.DisableOnStylus`

Ignore all touchscreen inputs if a stylus is in proximity.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/iptsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/iptsd.nix)
