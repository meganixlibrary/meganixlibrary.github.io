---
title: "services.thinkfan"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.thinkfan"
license: "MIT"
options: 14
---

# services.thinkfan

## `services.thinkfan.enable`

Whether to enable thinkfan, a fan control program.

> **Note:** This module targets IBM/Lenovo thinkpads by default, for other hardware you will have configure it more carefully.

**Type:** `boolean`

**Default:**

```nix
false
```

**Related packages:**

- [`pkgs.thinkfan`](https://search.nixos.org/packages?show=thinkfan&sort=relevance&query=thinkfan)

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.extraArgs`

A list of extra command line arguments to pass to thinkfan. Check the `thinkfan(1)` manpage for available arguments.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-b"
  "0"
]
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.fans`

List of fans thinkfan will control.

> **Note:** This section slightly departs from the thinkfan.conf syntax. The type and path must be specified like this:
>
> ```
>   type = "tpacpi";
>   query = "/proc/acpi/ibm/fan";
> ```
>
> instead of a single declaration like:
>
> ```
>   - tpacpi: /proc/acpi/ibm/fan
> ```

**Type:** `list of (open submodule of attribute set of (YAML 1.1 value))`

**Default:**

```nix
[
  {
    query = "/proc/acpi/ibm/fan";
    type = "tpacpi";
  }
]
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.fans.*.indices`

A list of fans to pick in case multiple fans match the query.

> **Note:** Indices start from 0.

**Type:** `null or (list of (unsigned integer, meaning >=0))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.fans.*.query`

The query string used to match one or more fans: can be a fullpath to the temperature file (single fan) or a fullpath to a driver directory (multiple fans).

> **Note:** When multiple fans match, the query can be restricted using the `name` or `indices` options.

**Type:** `string`

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.fans.*.type`

The fan type, can be `hwmon` for standard fans,

`atasmart` to read the temperature via S.M.A.R.T (requires smartSupport to be enabled),

`tpacpi` for the legacy thinkpac_acpi driver, or

`nvml` for the (proprietary) nVidia driver.

**Type:** `one of "hwmon", "atasmart", "tpacpi", "nvml"`

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.levels`

\[LEVEL LOW HIGH\]

LEVEL is the fan level to use: it can be an integer (0-7 with thinkpad_acpi), "level auto" (to keep the default firmware behavior), "level full-speed" or "level disengaged" (to run the fan as fast as possible). LOW is the temperature at which to step down to the previous level. HIGH is the temperature at which to step up to the next level. All numbers are integers.

**Type:** `list of (tuple of (unsigned integer, meaning >=0, or one of "level auto", "level full-speed", "level disengaged") (unsigned integer, meaning >=0) (unsigned integer, meaning >=0))`

**Default:**

```nix
[
  [
    0
    0
    55
  ]
  [
    1
    48
    60
  ]
  [
    2
    50
    61
  ]
  [
    3
    52
    63
  ]
  [
    6
    56
    65
  ]
  [
    7
    60
    85
  ]
  [
    "level auto"
    80
    32767
  ]
]
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.sensors`

List of temperature sensors thinkfan will monitor.

> **Note:** This section slightly departs from the thinkfan.conf syntax. The type and path must be specified like this:
>
> ```
>   type = "tpacpi";
>   query = "/proc/acpi/ibm/thermal";
> ```
>
> instead of a single declaration like:
>
> ```
>   - tpacpi: /proc/acpi/ibm/thermal
> ```

**Type:** `list of (open submodule of attribute set of (YAML 1.1 value))`

**Default:**

```nix
[
  {
    query = "/proc/acpi/ibm/thermal";
    type = "tpacpi";
  }
]
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.sensors.*.correction`

A list of values to be added to the temperature of each sensor, can be used to equalize small discrepancies in temperature ratings.

**Type:** `null or (list of signed integer)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.sensors.*.indices`

A list of sensors to pick in case multiple sensors match the query.

> **Note:** Indices start from 0.

**Type:** `null or (list of (unsigned integer, meaning >=0))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.sensors.*.query`

The query string used to match one or more sensors: can be a fullpath to the temperature file (single sensor) or a fullpath to a driver directory (multiple sensors).

> **Note:** When multiple sensors match, the query can be restricted using the `name` or `indices` options.

**Type:** `string`

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.sensors.*.type`

The sensor type, can be `hwmon` for standard sensors,

`atasmart` to read the temperature via S.M.A.R.T (requires smartSupport to be enabled),

`tpacpi` for the legacy thinkpac_acpi driver, or

`nvml` for the (proprietary) nVidia driver.

**Type:** `one of "hwmon", "atasmart", "tpacpi", "nvml"`

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.settings`

Thinkfan settings. Use this option to configure thinkfan settings not exposed in a NixOS option or to bypass one. Before changing this, read the `thinkfan.conf(5)` manpage and take a look at the example config file at <https://github.com/vmatare/thinkfan/blob/master/examples/thinkfan.yaml>

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)

## `services.thinkfan.smartSupport`

Whether to build thinkfan with S.M.A.R.T. support to read temperatures directly from hard disks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/thinkfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thinkfan.nix)
