---
title: "virtualisation.spiceUSBRedirection"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.spiceUSBRedirection"
license: "MIT"
options: 1
---

# virtualisation.spiceUSBRedirection

## `virtualisation.spiceUSBRedirection.enable`

Install the SPICE USB redirection helper with setuid privileges. This allows unprivileged users to pass USB devices connected to this machine to libvirt VMs, both local and remote. Note that this allows users arbitrary access to USB devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/spice-usb-redirection.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/spice-usb-redirection.nix)
