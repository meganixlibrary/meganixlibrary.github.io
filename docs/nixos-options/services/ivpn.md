---
title: "services.ivpn"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ivpn"
license: "MIT"
options: 1
---

# services.ivpn

## `services.ivpn.enable`

This option enables iVPN daemon. This sets [`networking.firewall.checkReversePath`](../networking/firewall.md#networkingfirewallcheckreversepath) to "loose", which might be undesirable for security.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ivpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ivpn.nix)
