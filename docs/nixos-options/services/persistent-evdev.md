---
title: "services.persistent-evdev"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.persistent-evdev"
license: "MIT"
options: 2
---

# services.persistent-evdev

## `services.persistent-evdev.enable`

Whether to enable virtual input devices that persist even if the backing device is hotplugged.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/persistent-evdev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/persistent-evdev.nix)

## `services.persistent-evdev.devices`

A set of virtual proxy device labels with backing physical device ids.

Physical devices should already exist in `/dev/input/by-id/`. Proxy devices will be automatically given a `uinput-` prefix.

See the [project page](https://github.com/aiberia/persistent-evdev#example-usage-with-libvirt) for example configuration of virtual devices with libvirt and remember to add `uinput-*` devices to the qemu `cgroup_device_acl` list (see [`virtualisation.libvirtd.qemu.verbatimConfig`](../virtualisation/libvirtd.md#virtualisationlibvirtdqemuverbatimconfig)).

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  persist-mouse0 = "usb-Logitech_G403_Prodigy_Gaming_Mouse_078738533531-event-if01";
  persist-mouse1 = "usb-Logitech_G403_Prodigy_Gaming_Mouse_078738533531-event-mouse";
  persist-mouse2 = "usb-Logitech_G403_Prodigy_Gaming_Mouse_078738533531-if01-event-kbd";
  persist-keyboard0 = "usb-Microsoft_Natural®_Ergonomic_Keyboard_4000-event-kbd";
  persist-keyboard1 = "usb-Microsoft_Natural®_Ergonomic_Keyboard_4000-if01-event-kbd";
}
```

**Declared in:** [nixos/modules/services/misc/persistent-evdev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/persistent-evdev.nix)
