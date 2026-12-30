---
title: "services.toxvpn"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.toxvpn"
license: "MIT"
options: 4
---

# services.toxvpn

## `services.toxvpn.enable`

Whether to enable toxvpn running on startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/toxvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/toxvpn.nix)

## `services.toxvpn.auto_add_peers`

peers to automatically connect to on startup

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "toxid1"
  "toxid2"
]
```

**Declared in:** [nixos/modules/services/networking/toxvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/toxvpn.nix)

## `services.toxvpn.localip`

your ip on the vpn

**Type:** `string`

**Default:**

```nix
"10.123.123.1"
```

**Declared in:** [nixos/modules/services/networking/toxvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/toxvpn.nix)

## `services.toxvpn.port`

udp port for toxcore, port-forward to help with connectivity if you run many nodes behind one NAT

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
33445
```

**Declared in:** [nixos/modules/services/networking/toxvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/toxvpn.nix)
