---
title: "services.netfoil"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.netfoil"
license: "MIT"
options: 19
---

# services.netfoil

## `services.netfoil.enable`

Enable Netfoil, a minimal, filtering, DNS proxy

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.config`

Additional configuration options for Netfoil

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.doHIPs`

The DoH IPs to use for upstream DNS queries

**Type:** `string`

**Default:**

```nix
"1.1.1.2,1.0.0.2"
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.doHUrl`

The DoH URL to use for upstream DNS queries

**Type:** `string`

**Default:**

```nix
"https://security.cloudflare-dns.com/dns-query"
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.listen.ipAddress`

IP address on which Netfoil listens for incoming connections

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.listen.port`

Port on which Netfoil listens for incoming connections

**Type:** `signed integer`

**Default:**

```nix
53
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.logAllowed`

Log allowed DNS queries

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.logDenied`

Log denied DNS queries

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.allow.exact`

List of exact domain names to allow

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.allow.ipv4`

List of ipv4 CIDR ranges to allow

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.allow.ipv6`

List of ipv6 CIDR ranges to allow

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.allow.tld`

List of TLDs to allow

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.deny.exact`

List of exact domain names to deny

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.deny.ipv4`

List of ipv4 CIDR ranges to deny

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.deny.ipv6`

List of ipv6 CIDR ranges to deny

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.deny.tld`

List of TLDs to deny

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.known.knownTlds`

List of known TLDs

**Type:** `list of string`

**Default:**

```nix
[
  ".com"
  ".net"
  ".org"
  ".edu"
  ".gov"
  ".mil"
  ".int"
]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.pin.a`

List of A records to pin \<domain:ipv4>

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)

## `services.netfoil.rules.pin.responseDomain`

List of domains to pin \<domain:domain>

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netfoil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netfoil.nix)
