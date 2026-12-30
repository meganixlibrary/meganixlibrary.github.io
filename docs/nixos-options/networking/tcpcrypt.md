---
title: "networking.tcpcrypt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.tcpcrypt"
license: "MIT"
options: 1
---

# networking.tcpcrypt

## `networking.tcpcrypt.enable`

Whether to enable opportunistic TCP encryption. If the other end speaks Tcpcrypt, then your traffic will be encrypted; otherwise it will be sent in clear text. Thus, Tcpcrypt alone provides no guarantees -- it is best effort. If, however, a Tcpcrypt connection is successful and any attackers that exist are passive, then Tcpcrypt guarantees privacy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tcpcrypt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tcpcrypt.nix)
