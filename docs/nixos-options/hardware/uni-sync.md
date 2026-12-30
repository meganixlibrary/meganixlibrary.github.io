---
title: "hardware.uni-sync"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.uni-sync"
license: "MIT"
options: 8
---

# hardware.uni-sync

## `hardware.uni-sync.enable`

Whether to enable udev rules and software for Lian Li Uni Controllers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/uni-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/uni-sync.nix)

## `hardware.uni-sync.package`

The uni-sync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.uni-sync
```

**Declared in:** [nixos/modules/hardware/uni-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/uni-sync.nix)

## `hardware.uni-sync.devices`

List of controllers with their configurations.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    device_id = "VID:1111/PID:11111/SN:1111111111";
    sync_rgb = true;
    channels = [
      {
        mode = "PWM";
      }
      {
        mode = "Manual";
        speed = 100;
      }
      {
        mode = "Manual";
        speed = 54;
      }
      {
        mode = "Manual";
        speed = 0;
      }
    ];
  }
  {
    device_id = "VID:1010/PID:10101/SN:1010101010";
    sync_rgb = false;
    channels = [
      {
        mode = "Manual";
        speed = 0;
      }
    ];
  }
]
```

**Declared in:** [nixos/modules/hardware/uni-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/uni-sync.nix)

## `hardware.uni-sync.devices.*.channels`

List of channels connected to the controller.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    mode = "PWM";
  }
  {
    mode = "Manual";
    speed = 100;
  }
  {
    mode = "Manual";
    speed = 54;
  }
  {
    mode = "Manual";
    speed = 0;
  }
]
```

**Declared in:** [nixos/modules/hardware/uni-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/uni-sync.nix)

## `hardware.uni-sync.devices.*.channels.*.mode`

"PWM" to enable PWM sync. "Manual" to set speed.

**Type:** `one of "Manual", "PWM"`

**Default:**

```nix
"Manual"
```

**Example:**

```nix
"PWM"
```

**Declared in:** [nixos/modules/hardware/uni-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/uni-sync.nix)

## `hardware.uni-sync.devices.*.channels.*.speed`

Fan speed as percentage (clamped between 0 and 100).

**Type:** `signed integer`

**Default:**

```nix
"50"
```

**Example:**

```nix
"100"
```

**Declared in:** [nixos/modules/hardware/uni-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/uni-sync.nix)

## `hardware.uni-sync.devices.*.device_id`

Unique device ID displayed at each startup.

**Type:** `string`

**Example:**

```nix
"VID:1111/PID:11111/SN:1111111111"
```

**Declared in:** [nixos/modules/hardware/uni-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/uni-sync.nix)

## `hardware.uni-sync.devices.*.sync_rgb`

Enable ARGB header sync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/uni-sync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/uni-sync.nix)
