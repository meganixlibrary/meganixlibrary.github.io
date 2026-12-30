---
title: "services.qemuGuest"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.qemuGuest"
license: "MIT"
options: 2
---

# services.qemuGuest

## `services.qemuGuest.enable`

Whether to enable the qemu guest agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/qemu-guest-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-guest-agent.nix)

## `services.qemuGuest.package`

The ga package to use.

**Type:** `package`

**Default:**

```nix
pkgs.qemu_kvm.ga
```

**Declared in:** [nixos/modules/virtualisation/qemu-guest-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-guest-agent.nix)
