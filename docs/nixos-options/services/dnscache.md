---
title: "services.dnscache"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dnscache"
license: "MIT"
options: 6
---

# services.dnscache

## `services.dnscache.enable`

Whether to run the dnscache caching dns server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/dnscache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscache.nix)

## `services.dnscache.package`

The djbdns package to use.

**Type:** `package`

**Default:**

```nix
pkgs.djbdns
```

**Declared in:** [nixos/modules/services/networking/dnscache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscache.nix)

## `services.dnscache.clientIps`

Client IP addresses (or prefixes) from which to accept connections.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
]
```

**Example:**

```nix
[
  "192.168"
  "172.23.75.82"
]
```

**Declared in:** [nixos/modules/services/networking/dnscache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscache.nix)

## `services.dnscache.domainServers`

Table of {hostname: server} pairs to use as authoritative servers for hosts (and subhosts). If entry for @ is not specified predefined list of root servers is used.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "@" = ["8.8.8.8" "8.8.4.4"];
  "example.com" = ["192.168.100.100"];
}
```

**Declared in:** [nixos/modules/services/networking/dnscache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscache.nix)

## `services.dnscache.forwardOnly`

Whether to treat root servers (for @) as caching servers, requesting addresses the same way a client does. This is needed if you want to use e.g. Google DNS as your upstream DNS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/dnscache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscache.nix)

## `services.dnscache.ip`

IP address on which to listen for connections.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/dnscache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscache.nix)
