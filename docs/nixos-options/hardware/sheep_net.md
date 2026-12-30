---
title: "hardware.sheep_net"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.sheep_net"
license: "MIT"
options: 1
---

# hardware.sheep_net

## `hardware.sheep_net.enable`

Enables sheep_net udev rules, ensures 'sheep_net' group exists, and adds sheep-net to boot.kernelModules and boot.extraModulePackages

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/sheep-net.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sheep-net.nix)
