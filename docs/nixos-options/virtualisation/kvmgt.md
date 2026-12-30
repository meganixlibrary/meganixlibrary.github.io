---
title: "virtualisation.kvmgt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.kvmgt"
license: "MIT"
options: 4
---

# virtualisation.kvmgt

## `virtualisation.kvmgt.enable`

Whether to enable KVMGT (iGVT-g) VGPU support. When enabled on a host, allows Qemu/KVM guests to share host's Intel integrated graphics card. Currently only one graphical device can be shared. To allow host users to access the device without root add them to the kvm group: `users.extraUsers.<yourusername>.extraGroups = [ "kvm" ];` .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/kvmgt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/kvmgt.nix)

## `virtualisation.kvmgt.device`

PCI ID of graphics card. You can figure it with `ls /sys/class/mdev_bus`.

**Type:** `string`

**Default:**

```nix
"0000:00:02.0"
```

**Declared in:** [nixos/modules/virtualisation/kvmgt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/kvmgt.nix)

## `virtualisation.kvmgt.vgpus`

Virtual GPUs of the host to be used in Qemu. You can find devices via `ls /sys/bus/pci/devices/*/mdev_supported_types` and find info about device via `cat /sys/bus/pci/devices/*/mdev_supported_types/i915-GVTg_V5_4/description`

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  i915-GVTg_V5_8 = {
    uuid = [
      "a297db4a-f4c2-11e6-90f6-d3b88d6c9525"
    ];
  };
}
```

**Declared in:** [nixos/modules/virtualisation/kvmgt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/kvmgt.nix)

## `virtualisation.kvmgt.vgpus.<name>.uuid`

UUID(s) of VGPU device. You can generate one with `libossp_uuid`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/virtualisation/kvmgt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/kvmgt.nix)
