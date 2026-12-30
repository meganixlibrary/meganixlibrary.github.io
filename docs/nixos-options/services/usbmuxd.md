---
title: "services.usbmuxd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.usbmuxd"
license: "MIT"
options: 4
---

# services.usbmuxd

## `services.usbmuxd.enable`

Enable the usbmuxd ("USB multiplexing daemon") service. This daemon is in charge of multiplexing connections over USB to an iOS device. This is needed for transferring data from and to iOS devices (see ifuse). Also this may enable plug-n-play tethering for iPhones.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/usbmuxd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/usbmuxd.nix)

## `services.usbmuxd.package`

Which package to use for the usbmuxd daemon.

**Type:** `package`

**Default:**

```nix
pkgs.usbmuxd
```

**Related packages:**

- [`pkgs.usbmuxd`](https://search.nixos.org/packages?show=usbmuxd&sort=relevance&query=usbmuxd)
- [`pkgs.usbmuxd2`](https://search.nixos.org/packages?show=usbmuxd2&sort=relevance&query=usbmuxd2)

**Declared in:** [nixos/modules/services/hardware/usbmuxd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/usbmuxd.nix)

## `services.usbmuxd.group`

The group usbmuxd should use to run after startup.

**Type:** `string`

**Default:**

```nix
"usbmux"
```

**Declared in:** [nixos/modules/services/hardware/usbmuxd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/usbmuxd.nix)

## `services.usbmuxd.user`

The user usbmuxd should use to run after startup.

**Type:** `string`

**Default:**

```nix
"usbmux"
```

**Declared in:** [nixos/modules/services/hardware/usbmuxd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/usbmuxd.nix)
