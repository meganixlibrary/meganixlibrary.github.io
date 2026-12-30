---
title: "services.go-shadowsocks2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.go-shadowsocks2"
license: "MIT"
options: 2
---

# services.go-shadowsocks2

## `services.go-shadowsocks2.server.enable`

Whether to enable go-shadowsocks2 server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/go-shadowsocks2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-shadowsocks2.nix)

## `services.go-shadowsocks2.server.listenAddress`

Server listen address or URL

**Type:** `string`

**Example:**

```nix
"ss://AEAD_CHACHA20_POLY1305:your-password@:8488"
```

**Declared in:** [nixos/modules/services/networking/go-shadowsocks2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-shadowsocks2.nix)
