---
title: "virtualisation.vmware"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.vmware"
license: "MIT"
options: 7
---

# virtualisation.vmware

## `virtualisation.vmware.guest.enable`

Whether to enable VMWare Guest Support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/vmware-guest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/vmware-guest.nix)

## `virtualisation.vmware.guest.package`

Package providing open-vm-tools.

**Type:** `package`

**Default:**

```nix
if config.virtualisation.vmware.headless then pkgs.open-vm-tools-headless else pkgs.open-vm-tools;
```

**Example:**

```nix
pkgs.open-vm-tools
```

**Declared in:** [nixos/modules/virtualisation/vmware-guest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/vmware-guest.nix)

## `virtualisation.vmware.guest.headless`

Whether to disable X11-related features.

**Type:** `boolean`

**Default:**

```nix
!config.services.xserver.enable
```

**Declared in:** [nixos/modules/virtualisation/vmware-guest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/vmware-guest.nix)

## `virtualisation.vmware.host.enable`

This enables VMware host virtualisation for running VMs.

> **Important:** `vmware-vmx` will cause kcompactd0 due to `Transparent Hugepages` feature in kernel. Apply `[ "transparent_hugepage=never" ]` in option [`boot.kernelParams`](../boot.md#bootkernelparams) to disable them.

> **Note:** If that didn't work disable `TRANSPARENT_HUGEPAGE`, `COMPACTION` configs and recompile kernel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/vmware-host.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/vmware-host.nix)

## `virtualisation.vmware.host.package`

The vmware-workstation package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vmware-workstation
```

**Declared in:** [nixos/modules/virtualisation/vmware-host.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/vmware-host.nix)

## `virtualisation.vmware.host.extraConfig`

Add extra config to /etc/vmware/config

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  # Allow unsupported device's OpenGL and Vulkan acceleration for guest vGPU
  mks.gl.allowUnsupportedDrivers = "TRUE"
  mks.vk.allowUnsupportedDevices = "TRUE"
''
```

**Declared in:** [nixos/modules/virtualisation/vmware-host.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/vmware-host.nix)

## `virtualisation.vmware.host.extraPackages`

Extra packages to be used with VMware host.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"with pkgs; [ ntfs3g ]"
```

**Declared in:** [nixos/modules/virtualisation/vmware-host.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/vmware-host.nix)
