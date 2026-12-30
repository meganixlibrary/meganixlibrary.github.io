---
title: "services.agate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.agate"
license: "MIT"
options: 9
---

# services.agate

## `services.agate.enable`

Whether to enable Agate Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)

## `services.agate.package`

The agate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.agate
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)

## `services.agate.addresses`

Addresses to listen on, IP:PORT, if you haven't disabled forwarding only set IPv4.

**Type:** `list of string`

**Default:**

```nix
[
  "0.0.0.0:1965"
]
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)

## `services.agate.certificatesDir`

Root of the certificate directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/agate/certificates"
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)

## `services.agate.contentDir`

Root of the content directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/agate/content"
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)

## `services.agate.extraArgs`

Extra arguments to use running agate.

**Type:** `list of string`

**Default:**

```nix
[
  ""
]
```

**Example:**

```nix
[
  "--log-ip"
]
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)

## `services.agate.hostnames`

Domain name of this Gemini server, enables checking hostname and port in requests. (multiple occurrences means basic vhosts)

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)

## `services.agate.language`

RFC 4646 Language code for text/gemini documents.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)

## `services.agate.onlyTls_1_3`

Only use TLSv1.3 (default also allows TLSv1.2).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/agate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/agate.nix)
