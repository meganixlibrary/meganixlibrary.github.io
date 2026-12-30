---
title: "virtualisation.host"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.host"
license: "MIT"
options: 1
---

# virtualisation.host

## `virtualisation.host.pkgs`

Package set to use for the host-specific packages of the VM runner. Changing this to e.g. a Darwin package set allows running NixOS VMs on Darwin.

**Type:** `An evaluation of Nixpkgs; the top level attribute set of packages`

**Default:**

```nix
pkgs
```

**Example:**

```nix
import pkgs.path { system = "aarch64-darwin"; }
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)
