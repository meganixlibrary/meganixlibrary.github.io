---
title: "virtualisation.sharedDirectories"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.sharedDirectories"
license: "MIT"
options: 5
---

# virtualisation.sharedDirectories

## `virtualisation.sharedDirectories`

An attributes set of directories that will be shared with the virtual machine using virtiofs on Linux hosts and VirtFS (9P filesystem over VirtIO) on other hosts. The attribute name will be used as the mount tag.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my-share = {
    source = "/path/to/be/shared";
    target = "/mnt/shared";
  };
}
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.sharedDirectories.<name>.cache`

Cache policy for the virtiofs daemon.

For details refer to the [virtiofsd documentation](https://virtio-fs.gitlab.io/virtiofsd/doc/virtiofsd/passthrough/enum.CachePolicy.html).

Effective on Linux hosts only. Ignored when using VirtFS (9P) (the default on non-Linux hosts).

**Type:** `one of "auto", "always", "metadata", "never"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.sharedDirectories.<name>.source`

The path of the directory to share, can be a shell variable

**Type:** `string`

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.sharedDirectories.<name>.target`

The mount point of the directory inside the virtual machine

**Type:** `absolute path`

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.sharedDirectories.<name>.writable`

Whether the directory is writable on the host and guest.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)
