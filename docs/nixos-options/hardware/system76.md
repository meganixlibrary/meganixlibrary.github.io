---
title: "hardware.system76"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.system76"
license: "MIT"
options: 4
---

# hardware.system76

## `hardware.system76.enableAll`

Whether to enable all recommended configuration for system76 systems.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/system-76.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/system-76.nix)

## `hardware.system76.firmware-daemon.enable`

Whether to enable the system76 firmware daemon

**Type:** `boolean`

**Default:**

```nix
config.hardware.system76.enableAll
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/system-76.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/system-76.nix)

## `hardware.system76.kernel-modules.enable`

Whether to make the system76 out-of-tree kernel modules available

**Type:** `boolean`

**Default:**

```nix
config.hardware.system76.enableAll
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/system-76.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/system-76.nix)

## `hardware.system76.power-daemon.enable`

Whether to enable the system76 power daemon

**Type:** `boolean`

**Default:**

```nix
config.hardware.system76.enableAll
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/system-76.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/system-76.nix)
