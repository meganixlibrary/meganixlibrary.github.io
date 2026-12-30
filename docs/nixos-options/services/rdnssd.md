---
title: "services.rdnssd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rdnssd"
license: "MIT"
options: 1
---

# services.rdnssd

## `services.rdnssd.enable`

Whether to enable the RDNSS daemon (`rdnssd`), which configures DNS servers in `/etc/resolv.conf` from RDNSS advertisements sent by IPv6 routers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/rdnssd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rdnssd.nix)
