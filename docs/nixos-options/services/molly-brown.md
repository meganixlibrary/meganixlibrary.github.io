---
title: "services.molly-brown"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.molly-brown"
license: "MIT"
options: 7
---

# services.molly-brown

## `services.molly-brown.enable`

Whether to enable Molly-Brown Gemini server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/molly-brown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/molly-brown.nix)

## `services.molly-brown.certPath`

Path to TLS certificate. An ACME certificate and key may be shared with an HTTP server, but only if molly-brown has permissions allowing it to read such keys.

As an example:

```
systemd.services.molly-brown.serviceConfig.SupplementaryGroups =
  [ config.security.acme.certs."example.com".group ];
```

**Type:** `absolute path`

**Example:**

```nix
"/var/lib/acme/example.com/cert.pem"
```

**Declared in:** [nixos/modules/services/web-servers/molly-brown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/molly-brown.nix)

## `services.molly-brown.docBase`

Base directory for Gemini content.

**Type:** `absolute path`

**Example:**

```nix
"/var/lib/molly-brown"
```

**Declared in:** [nixos/modules/services/web-servers/molly-brown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/molly-brown.nix)

## `services.molly-brown.hostName`

The hostname to respond to requests for. Requests for URLs with other hosts will result in a status 53 (PROXY REQUEST REFUSED) response.

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/web-servers/molly-brown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/molly-brown.nix)

## `services.molly-brown.keyPath`

Path to TLS key. See `CertPath`.

**Type:** `absolute path`

**Example:**

```nix
"/var/lib/acme/example.com/key.pem"
```

**Declared in:** [nixos/modules/services/web-servers/molly-brown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/molly-brown.nix)

## `services.molly-brown.port`

TCP port for molly-brown to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1965
```

**Declared in:** [nixos/modules/services/web-servers/molly-brown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/molly-brown.nix)

## `services.molly-brown.settings`

molly-brown configuration. Refer to <https://tildegit.org/solderpunk/molly-brown/src/branch/master/example.conf> for details on supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-servers/molly-brown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/molly-brown.nix)
