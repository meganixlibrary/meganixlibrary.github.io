---
title: "services.intel-lpmd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.intel-lpmd"
license: "MIT"
options: 4
---

# services.intel-lpmd

## `services.intel-lpmd.enable`

Whether to enable Intel's low power mode daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/intel-lpmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/intel-lpmd.nix)

## `services.intel-lpmd.package`

The intel-lpmd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.intel-lpmd
```

**Declared in:** [nixos/modules/services/hardware/intel-lpmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/intel-lpmd.nix)

## `services.intel-lpmd.configFile`

XML configuration file passed to the daemon with `--config`. It takes precedence over the platform configuration files in `/etc/intel_lpmd`. Process classification rules still load from `/etc/intel_lpmd`.

The module links the shipped configuration files into `/etc/intel_lpmd`. Use [`environment.etc`](../environment.md#environmentetc) to replace or disable individual files.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./intel_lpmd_config.xml
```

**Declared in:** [nixos/modules/services/hardware/intel-lpmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/intel-lpmd.nix)

## `services.intel-lpmd.configOverrides`

Top-level elements to set in every shipped platform configuration file, `intel_lpmd_config*.xml`. Elements missing from a file are added to it. The daemon refuses to start if an element is unknown or has an invalid value.

See `intel_lpmd_config.xml(5)` and the [shipped configuration files](https://github.com/intel/intel-lpmd/tree/main/data) for available elements. Use [`services.intel-lpmd.configFile`](#servicesintel-lpmdconfigfile) to change nested elements such as `States`.

**Type:** `attribute set of (signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BalancedDef = 0;
  PowersaverDef = 0;
}
```

**Declared in:** [nixos/modules/services/hardware/intel-lpmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/intel-lpmd.nix)
