---
title: "services.nextdns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nextdns"
license: "MIT"
options: 2
---

# services.nextdns

## `services.nextdns.enable`

Whether to enable the NextDNS DNS/53 to DoH Proxy service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nextdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextdns.nix)

## `services.nextdns.arguments`

Additional arguments to be passed to nextdns run.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-config"
  "10.0.3.0/24=abcdef"
]
```

**Declared in:** [nixos/modules/services/networking/nextdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextdns.nix)
