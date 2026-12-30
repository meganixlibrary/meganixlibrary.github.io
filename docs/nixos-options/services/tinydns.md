---
title: "services.tinydns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tinydns"
license: "MIT"
options: 3
---

# services.tinydns

## `services.tinydns.enable`

Whether to run the tinydns dns server

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tinydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinydns.nix)

## `services.tinydns.data`

The DNS data to serve, in the format described by `tinydns-data(8)`

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/tinydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinydns.nix)

## `services.tinydns.ip`

IP address on which to listen for connections

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/tinydns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tinydns.nix)
