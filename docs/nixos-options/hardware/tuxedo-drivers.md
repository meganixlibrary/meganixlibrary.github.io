---
title: "hardware.tuxedo-drivers"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.tuxedo-drivers"
license: "MIT"
options: 4
---

# hardware.tuxedo-drivers

## `hardware.tuxedo-drivers.enable`

Whether to enable The tuxedo-drivers driver enables access to the following on TUXEDO notebooks:

- Driver for Fn-keys
- SysFS control of brightness/color/mode for most TUXEDO keyboards
- Hardware I/O driver for TUXEDO Control Center

For more inforation it is best to check at the source code description: <https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers> .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/tuxedo-drivers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/tuxedo-drivers.nix)

## `hardware.tuxedo-drivers.settings.charging-priority`

These options manage the trade-off between battery charging and CPU performance when the USB-C power supply cannot provide sufficient power for both simultaneously:

- `charge_battery` prioritizes battery charging (driver default)
- `performance` prioritizes maximum CPU performance

**Type:** `null or one of "charge_battery", "performance"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/tuxedo-drivers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/tuxedo-drivers.nix)

## `hardware.tuxedo-drivers.settings.charging-profile`

The maximum charge level to help reduce battery wear:

- `high_capacity` charges to 100% (driver default)
- `balanced` charges to 90%
- `stationary` charges to 80% (maximum lifespan)

**Note:** Regardless of the configured charging profile, the operating system will always report the battery as being charged to 100%.

**Type:** `null or one of "high_capacity", "balanced", "stationary"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/tuxedo-drivers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/tuxedo-drivers.nix)

## `hardware.tuxedo-drivers.settings.fn-lock`

Enables or disables the laptop keyboard's Function (Fn) lock at boot.

When set to `true`, the Fn lock is enabled, allowing the function keys (F1–F12) to control brightness, volume etc.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/tuxedo-drivers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/tuxedo-drivers.nix)
