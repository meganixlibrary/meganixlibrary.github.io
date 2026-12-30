---
title: "services.acme-dns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.acme-dns"
license: "MIT"
options: 16
---

# services.acme-dns

## `services.acme-dns.enable`

Whether to enable acme-dns.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.package`

The acme-dns package to use.

**Type:** `package`

**Default:**

```nix
pkgs.acme-dns
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings`

Free-form settings written directly to the `acme-dns.cfg` file. Refer to <https://github.com/joohoi/acme-dns/blob/master/README.md#configuration> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.api.disable_registration`

Whether to disable the HTTP registration endpoint.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.api.ip`

IP to bind the HTTP API on.

**Type:** `string`

**Default:**

```nix
"[::]"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.api.port`

Listen port for the HTTP API.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.api.tls`

TLS backend to use.

**Type:** `one of "letsencrypt", "letsencryptstaging", "cert", "none"`

**Default:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.database.connection`

Database connection string.

**Type:** `string`

**Default:**

```nix
"/var/lib/acme-dns/acme-dns.db"
```

**Example:**

```nix
"postgres://user:password@localhost/acmedns"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.database.engine`

Database engine to use.

**Type:** `one of "sqlite", "postgres"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.general.domain`

Domain name to serve the requests off of.

**Type:** `string`

**Example:**

```nix
"acme-dns.example.com"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.general.listen`

IP+port combination to bind and serve the DNS server on.

**Type:** `string`

**Default:**

```nix
"[::]:53"
```

**Example:**

```nix
"127.0.0.1:53"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.general.nsadmin`

Zone admin email address for `SOA`.

**Type:** `string`

**Example:**

```nix
"admin.example.com"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.general.nsname`

Zone name server.

**Type:** `string`

**Example:**

```nix
"acme-dns.example.com"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.general.protocol`

Protocols to serve DNS responses on.

**Type:** `one of "both", "both4", "both6", "udp", "udp4", "udp6", "tcp", "tcp4", "tcp6"`

**Default:**

```nix
"both"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.general.records`

Predefined DNS records served in addition to the `_acme-challenge` TXT records.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  # replace with your acme-dns server's public IPv4
  "acme-dns.example.com. A 198.51.100.1"
  # replace with your acme-dns server's public IPv6
  "acme-dns.example.com. AAAA 2001:db8::1"
  # acme-dns.example.com should resolve any *.acme-dns.example.com records
  "acme-dns.example.com. NS acme-dns.example.com."
]
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)

## `services.acme-dns.settings.logconfig.loglevel`

Level to log on.

**Type:** `one of "error", "warning", "info", "debug"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/acme-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/acme-dns.nix)
