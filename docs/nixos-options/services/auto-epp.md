---
title: "services.auto-epp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.auto-epp"
license: "MIT"
options: 5
---

# services.auto-epp

## `services.auto-epp.enable`

Whether to enable auto-epp for amd active pstate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/auto-epp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/auto-epp.nix)

## `services.auto-epp.package`

The auto-epp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.auto-epp
```

**Declared in:** [nixos/modules/services/hardware/auto-epp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/auto-epp.nix)

## `services.auto-epp.settings`

Settings for the auto-epp application. See upstream example: <https://github.com/jothi-prasath/auto-epp/blob/master/sample-auto-epp.conf>

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/auto-epp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/auto-epp.nix)

## `services.auto-epp.settings.Settings.epp_state_for_AC`

energy_performance_preference when on plugged in

> **Note:** See available epp states by running: `cat /sys/devices/system/cpu/cpu0/cpufreq/energy_performance_available_preferences`

**Type:** `string`

**Default:**

```nix
"balance_performance"
```

**Declared in:** [nixos/modules/services/hardware/auto-epp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/auto-epp.nix)

## `services.auto-epp.settings.Settings.epp_state_for_BAT`

`energy_performance_preference` when on battery

> **Note:** See available epp states by running: `cat /sys/devices/system/cpu/cpu0/cpufreq/energy_performance_available_preferences`

**Type:** `string`

**Default:**

```nix
"power"
```

**Declared in:** [nixos/modules/services/hardware/auto-epp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/auto-epp.nix)
