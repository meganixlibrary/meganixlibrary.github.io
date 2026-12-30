---
title: "programs.wireshark"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.wireshark"
license: "MIT"
options: 4
---

# programs.wireshark

## `programs.wireshark.enable`

Whether to add Wireshark to the global environment and create a 'wireshark' group. To configure what users can capture, set the `dumpcap.enable` and `usbmon.enable` options. By default, users in the 'wireshark' group are allowed to capture network traffic but not USB traffic.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/wireshark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wireshark.nix)

## `programs.wireshark.package`

The wireshark-cli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wireshark-cli
```

**Example:**

```nix
wireshark
```

**Declared in:** [nixos/modules/programs/wireshark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wireshark.nix)

## `programs.wireshark.dumpcap.enable`

Whether to allow users in the 'wireshark' group to capture network traffic. This configures a setcap wrapper for 'dumpcap' for users in the 'wireshark' group.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wireshark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wireshark.nix)

## `programs.wireshark.usbmon.enable`

Whether to allow users in the 'wireshark' group to capture USB traffic. This adds udev rules to give users in the 'wireshark' group read permissions to all devices in the usbmon subsystem.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/wireshark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wireshark.nix)
