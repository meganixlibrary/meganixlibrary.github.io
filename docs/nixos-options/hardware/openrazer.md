---
title: "hardware.openrazer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.openrazer"
license: "MIT"
options: 12
---

# hardware.openrazer

## `hardware.openrazer.enable`

Whether to enable OpenRazer drivers and userspace daemon .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.packages.daemon`

The openrazer-daemon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python3Packages.openrazer-daemon
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.packages.kernel`

The openrazer kernel package to use.

**Type:** `package`

**Default:**

```nix
config.boot.kernelPackages.openrazer
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.batteryNotifier`

Settings for device battery notifications.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.batteryNotifier.enable`

Mouse battery notifier.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.batteryNotifier.frequency`

How often battery notifications should be shown (in seconds). A value of 0 disables notifications.

**Type:** `signed integer`

**Default:**

```nix
600
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.batteryNotifier.percentage`

At what battery percentage the device should reach before sending notifications.

**Type:** `signed integer`

**Default:**

```nix
33
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.devicesOffOnScreensaver`

Turn off the devices when the systems screensaver kicks in.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.keyStatistics`

Collects number of keypresses per hour per key used to generate a heatmap.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.syncEffectsEnabled`

Set the sync effects flag to true so any assignment of effects will work across devices.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.users`

Usernames to be added to the "openrazer" group, so that they can start and interact with the OpenRazer userspace daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)

## `hardware.openrazer.verboseLogging`

Whether to enable verbose logging. Logs debug messages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/openrazer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/openrazer.nix)
