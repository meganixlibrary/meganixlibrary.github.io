---
title: "virtualisation.efi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.efi"
license: "MIT"
options: 4
---

# virtualisation.efi

## `virtualisation.efi.OVMF`

The OVMFFull package to use.

**Type:** `package`

**Default:**

```nix
pkgs.OVMFFull
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.efi.firmware`

Firmware binary for EFI implementation, defaults to OVMF.

**Type:** `absolute path`

**Default:**

```nix
cfg.efi.OVMF.firmware
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.efi.keepVariables`

Whether to keep EFI variable values from the generated system image

**Type:** `boolean`

**Default:**

```nix
cfg.useBootLoader
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.efi.variables`

Platform-specific flash binary for EFI variables, implementation-dependent to the EFI firmware. Defaults to OVMF.

**Type:** `absolute path`

**Default:**

```nix
cfg.efi.OVMF.variables
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)
