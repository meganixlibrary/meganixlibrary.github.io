---
title: "hardware.sensor"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.sensor"
license: "MIT"
options: 7
---

# hardware.sensor

## `hardware.sensor.hddtemp.enable`

Enable this option to support HDD/SSD temperature sensors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/sensor/hddtemp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sensor/hddtemp.nix)

## `hardware.sensor.hddtemp.dbEntries`

Additional DB entries

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/hardware/sensor/hddtemp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sensor/hddtemp.nix)

## `hardware.sensor.hddtemp.drives`

List of drives or shell expressions that expand to drives to monitor. Expressions are evaluated when the service starts, so shell wildcards and command substitutions can be used.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/hardware/sensor/hddtemp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sensor/hddtemp.nix)

## `hardware.sensor.hddtemp.extraArgs`

Additional arguments passed to the daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/hardware/sensor/hddtemp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sensor/hddtemp.nix)

## `hardware.sensor.hddtemp.unit`

Celsius or Fahrenheit

**Type:** `one of "C", "F"`

**Default:**

```nix
"C"
```

**Declared in:** [nixos/modules/hardware/sensor/hddtemp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sensor/hddtemp.nix)

## `hardware.sensor.iio.enable`

Enable this option to support IIO sensors with iio-sensor-proxy.

IIO sensors are used for orientation and ambient light sensors on some mobile devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/sensor/iio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sensor/iio.nix)

## `hardware.sensor.iio.package`

The iio-sensor-proxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.iio-sensor-proxy
```

**Declared in:** [nixos/modules/hardware/sensor/iio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sensor/iio.nix)
