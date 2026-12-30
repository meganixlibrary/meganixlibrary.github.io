---
title: "hardware.fw-fanctrl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.fw-fanctrl"
license: "MIT"
options: 14
---

# hardware.fw-fanctrl

## `hardware.fw-fanctrl.enable`

Whether to enable the fw-fanctrl systemd service and install the needed packages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.package`

The fw-fanctrl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fw-fanctrl
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.disableBatteryTempCheck`

Disable checking battery temperature sensor

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.frameworkToolPackage`

The framework-tool package to use.

**Type:** `package`

**Default:**

```nix
pkgs.framework-tool
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.keepDefaultStrategies`

Keep the default strategies of the fw-fanctrl package. Set this to false if you only want to see your own strategies defined with `hardware.fw-fanctrl.config.strategies`

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings`

Additional config entries for the fw-fanctrl service (documentation: <https://github.com/TamtamHero/fw-fanctrl/blob/main/doc/configuration.md>)

**Type:** `open submodule of attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings.defaultStrategy`

Default strategy to use

**Type:** `string`

**Default:**

```nix
"lazy"
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings.strategies`

Additional strategies which can be used by fw-fanctrl

**Type:** `attribute set of (open submodule of attribute set of (JSON value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings.strategies.<name>.fanSpeedUpdateFrequency`

How often the fan speed should be updated in seconds

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings.strategies.<name>.movingAverageInterval`

Interval (seconds) of the last temperatures to use to calculate the average temperature

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
25
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings.strategies.<name>.speedCurve`

How should the speed curve look like

**Type:** `list of (open submodule of attribute set of (JSON value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings.strategies.<name>.speedCurve.*.speed`

Percent how fast the fan should run at

**Type:** `integer between 0 and 100 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings.strategies.<name>.speedCurve.*.temp`

Temperature in °C at which the fan speed should be changed

**Type:** `floating point number or signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)

## `hardware.fw-fanctrl.settings.strategyOnDischarging`

Default strategy on discharging

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/hardware/fw-fanctrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/fw-fanctrl.nix)
