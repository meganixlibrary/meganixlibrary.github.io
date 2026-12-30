---
title: "hardware.logitech"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.logitech"
license: "MIT"
options: 4
---

# hardware.logitech

## `hardware.logitech.lcd.enable`

Whether to enable support for Logitech LCD Devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/logitech.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/logitech.nix)

## `hardware.logitech.lcd.devices`

List of USB device ids supported by g15daemon.

You most likely do not need to change this.

**Type:** `list of string`

**Default:**

```nix
[
  "0a07"
  "c222"
  "c225"
  "c227"
  "c251"
]
```

**Declared in:** [nixos/modules/hardware/logitech.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/logitech.nix)

## `hardware.logitech.lcd.startWhenNeeded`

Only run the service when an actual supported device is plugged.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/logitech.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/logitech.nix)

## `hardware.logitech.wireless.enable`

Whether to enable support for Logitech Wireless Devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/logitech.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/logitech.nix)
