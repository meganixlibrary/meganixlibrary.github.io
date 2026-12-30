---
title: "services.oidentd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.oidentd"
license: "MIT"
options: 1
---

# services.oidentd

## `services.oidentd.enable`

Whether to enable ‘oidentd’, an implementation of the Ident protocol (RFC 1413). It allows remote systems to identify the name of the user associated with a TCP connection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/oidentd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/oidentd.nix)
