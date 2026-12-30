---
title: "hardware.bumblebee"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.bumblebee"
license: "MIT"
options: 5
---

# hardware.bumblebee

## `hardware.bumblebee.enable`

Enable the bumblebee daemon to manage Optimus hybrid video cards. This should power off secondary GPU until its use is requested by running an application with optirun.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/video/bumblebee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/bumblebee.nix)

## `hardware.bumblebee.connectDisplay`

Set to true if you intend to connect your discrete card to a monitor. This option will set up your Nvidia card for EDID discovery and to turn on the monitor signal.

Only nvidia driver is supported so far.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/video/bumblebee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/bumblebee.nix)

## `hardware.bumblebee.driver`

Set driver used by bumblebeed. Supported are nouveau and nvidia.

**Type:** `one of "nvidia", "nouveau"`

**Default:**

```nix
"nvidia"
```

**Declared in:** [nixos/modules/hardware/video/bumblebee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/bumblebee.nix)

## `hardware.bumblebee.group`

Group for bumblebee socket

**Type:** `string`

**Default:**

```nix
"wheel"
```

**Example:**

```nix
"video"
```

**Declared in:** [nixos/modules/hardware/video/bumblebee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/bumblebee.nix)

## `hardware.bumblebee.pmMethod`

Set preferred power management method for unused card.

**Type:** `one of "auto", "bbswitch", "switcheroo", "none"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/hardware/video/bumblebee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/bumblebee.nix)
