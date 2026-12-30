---
title: "programs.tcpdump"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.tcpdump"
license: "MIT"
options: 1
---

# programs.tcpdump

## `programs.tcpdump.enable`

Whether to configure a setcap wrapper for tcpdump. To use it, add your user to the `pcap` group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/tcpdump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tcpdump.nix)
