---
title: "services.thermald"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.thermald"
license: "MIT"
options: 5
---

# services.thermald

## `services.thermald.enable`

Whether to enable thermald, the temperature management daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/thermald.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thermald.nix)

## `services.thermald.package`

The thermald package to use.

**Type:** `package`

**Default:**

```nix
pkgs.thermald
```

**Declared in:** [nixos/modules/services/hardware/thermald.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thermald.nix)

## `services.thermald.configFile`

The thermald manual configuration file.

Leave unspecified to run with the `--adaptive` flag instead which will have thermald use your computer's DPTF adaptive tables.

See `man thermald` for more information.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/thermald.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thermald.nix)

## `services.thermald.debug`

Whether to enable debug logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/thermald.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thermald.nix)

## `services.thermald.ignoreCpuidCheck`

Whether to ignore the cpuid check to allow running on unsupported platforms

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/thermald.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/thermald.nix)
