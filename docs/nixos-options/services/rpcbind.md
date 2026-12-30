---
title: "services.rpcbind"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rpcbind"
license: "MIT"
options: 1
---

# services.rpcbind

## `services.rpcbind.enable`

Whether to enable `rpcbind`, an ONC RPC directory service notably used by NFS and NIS, and which can be queried using the `rpcinfo(1)` command. `rpcbind` is a replacement for `portmap`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/rpcbind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rpcbind.nix)
