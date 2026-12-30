---
title: "<imports = [ pkgs.snid.services.default ]>"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=%3Cimports%20%3D%20%5B%20pkgs.snid.services.default%20%5D%3E"
license: "MIT"
options: 10
---

# \<imports = \[ pkgs.snid.services.default \]>

## `<imports = [ pkgs.snid.services.default ]>`

This is a [modular service](https://nixos.org/manual/nixos/unstable/#modular-services), which can be imported into a NixOS configuration using the [`system.services`](https://search.nixos.org/options?channel=unstable&show=system.services&query=modular+service) option.

**Type:** `submodule`

## `<imports = [ pkgs.snid.services.default ]>.snid.package`

Package to use for snid.

**Type:** `package`

**Default:**

```nix
"The snid package that provided this module."
```

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)

## `<imports = [ pkgs.snid.services.default ]>.snid.backendCidrs`

Subnets to which connections may be forwarded. Connections to addresses outside these subnets are rejected. Used in `nat46` and `tcp` modes.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "2001:db8::/64"
  "192.0.2.0/24"
]
```

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)

## `<imports = [ pkgs.snid.services.default ]>.snid.backendPort`

Port number to connect to on the backend in TCP mode. If null, snid uses the same port as the inbound connection.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)

## `<imports = [ pkgs.snid.services.default ]>.snid.defaultHostname`

Hostname to use if a client does not include the SNI extension. If null, SNI-less connections will be terminated with a TLS alert.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)

## `<imports = [ pkgs.snid.services.default ]>.snid.listen`

Addresses to listen on, in go-listener syntax.

Examples: `"tcp:443"`, `"tcp:0.0.0.0:443"`, `"tcp:192.0.2.4:443"`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tcp:0.0.0.0:443"
]
```

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)

## `<imports = [ pkgs.snid.services.default ]>.snid.mode`

Proxy mode. One of `nat46`, `tcp`, or `unix`.

**Type:** `one of "nat46", "tcp", "unix"`

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)

## `<imports = [ pkgs.snid.services.default ]>.snid.nat46Prefix`

IPv6 prefix for the source address when connecting to the backend in NAT46 mode. The client's IPv4 address is placed in the lower 4 bytes.

Note: this prefix must be routed to the local host, e.g.

```
ip route add local 64:ff9b:1::/96 dev lo
```

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"64:ff9b:1::"
```

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)

## `<imports = [ pkgs.snid.services.default ]>.snid.proxyProto`

Use PROXY protocol v2 to convey the client IP address to the backend. Applicable in `tcp` and `unix` modes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)

## `<imports = [ pkgs.snid.services.default ]>.snid.unixDirectory`

Path to the directory containing UNIX domain sockets, used in `unix` mode.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [pkgs/by-name/sn/snid/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/sn/snid/service.nix)
