---
title: "hardware.xpadneo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.xpadneo"
license: "MIT"
options: 6
---

# hardware.xpadneo

## `hardware.xpadneo.enable`

Whether to enable the xpadneo driver for Xbox One wireless controllers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/xpadneo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/xpadneo.nix)

## `hardware.xpadneo.quirks`

Controller-specific quirk flags, keyed by MAC address. Flags are combined as a bitmask to address compatibility issues with specific controllers.

The value is a sum of individual flag values. For example, to apply flags 1, 2, and 4, use `7` (1 + 2 + 4). To apply flags 2, 4, and 32, use `38` (2 + 4 + 32).

See <https://github.com/atar-axis/xpadneo/blob/master/docs/CONFIGURATION.md> for available quirk flags and their values.

**Type:** `attribute set of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "11:22:33:44:55:66" = 7; # Applies flags 1 + 2 + 4
}
```

**Declared in:** [nixos/modules/hardware/xpadneo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/xpadneo.nix)

## `hardware.xpadneo.rumbleAttenuation`

Force feedback attenuation settings. Higher values reduce rumble strength.

See <https://github.com/atar-axis/xpadneo/blob/master/docs/CONFIGURATION.md> for more information.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  overall = 50;   # 50% overall rumble
  triggers = 50;  # 25% trigger rumble (50% of 50%)
}
```

**Declared in:** [nixos/modules/hardware/xpadneo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/xpadneo.nix)

## `hardware.xpadneo.rumbleAttenuation.overall`

Overall force feedback attenuation as a percentage. `0` means full rumble, `100` means no rumble. Applies to both main and trigger rumble.

**Type:** `integer between 0 and 100 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/hardware/xpadneo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/xpadneo.nix)

## `hardware.xpadneo.rumbleAttenuation.triggers`

Extra attenuation for trigger rumble as a percentage, applied on top of `overall`. For example, `overall = 50` and `triggers = 50` results in 50% main rumble and 25% trigger rumble. Set to `100` to disable trigger rumble while keeping main rumble. `null` means no extra trigger attenuation.

**Type:** `null or integer between 0 and 100 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/xpadneo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/xpadneo.nix)

## `hardware.xpadneo.settings`

Kernel module parameters for hid_xpadneo. These are passed directly to the module via modprobe.

See <https://github.com/atar-axis/xpadneo/blob/master/docs/CONFIGURATION.md> for available parameters and their values.

**Type:** `attribute set of (signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  disable_deadzones = 1;
  trigger_rumble_mode = 2;
  disable_shift_mode = 1;
}
```

**Declared in:** [nixos/modules/hardware/xpadneo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/xpadneo.nix)
