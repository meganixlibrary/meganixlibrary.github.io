---
title: "services.cloudflare-warp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cloudflare-warp"
license: "MIT"
options: 5
---

# services.cloudflare-warp

## `services.cloudflare-warp.enable`

Whether to enable Cloudflare Zero Trust client daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cloudflare-warp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-warp.nix)

## `services.cloudflare-warp.package`

The cloudflare-warp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cloudflare-warp
```

**Declared in:** [nixos/modules/services/networking/cloudflare-warp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-warp.nix)

## `services.cloudflare-warp.openFirewall`

Whether to enable opening UDP ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cloudflare-warp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-warp.nix)

## `services.cloudflare-warp.rootDir`

Working directory for the warp-svc daemon.

**Type:** `string`

**Default:**

```nix
"/var/lib/cloudflare-warp"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-warp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-warp.nix)

## `services.cloudflare-warp.udpPort`

The UDP port to open in the firewall. Warp uses port 2408 by default, but fallback ports can be used if that conflicts with another service. See the [firewall documentation](https://developers.cloudflare.com/cloudflare-one/connections/connect-devices/warp/deployment/firewall#warp-udp-ports) for the pre-configured available fallback ports.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2408
```

**Declared in:** [nixos/modules/services/networking/cloudflare-warp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-warp.nix)
