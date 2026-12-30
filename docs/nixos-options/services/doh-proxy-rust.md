---
title: "services.doh-proxy-rust"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.doh-proxy-rust"
license: "MIT"
options: 2
---

# services.doh-proxy-rust

## `services.doh-proxy-rust.enable`

Whether to enable doh-proxy-rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/doh-proxy-rust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-proxy-rust.nix)

## `services.doh-proxy-rust.flags`

A list of command-line flags to pass to doh-proxy. For details on the available options, see <https://github.com/jedisct1/doh-server#usage>.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--server-address=9.9.9.9:53"
]
```

**Declared in:** [nixos/modules/services/networking/doh-proxy-rust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-proxy-rust.nix)
