---
title: "services.hickory-dns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hickory-dns"
license: "MIT"
options: 15
---

# services.hickory-dns

## `services.hickory-dns.enable`

Whether to enable hickory-dns.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.package`

The hickory-dns package to use.

> **Note:** The package must provide `meta.mainProgram` which names the server binary; any other utilities (client, resolver) are not needed.

**Type:** `package`

**Default:**

```nix
pkgs.hickory-dns
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.configFile`

Path to an existing toml file to configure hickory-dns with.

This can usually be left unspecified, in which case it will be generated from the values in `settings`. If manually specified, then the options in `settings` are ignored.

**Type:** `absolute path`

**Default:**

```nix
let toml = pkgs.formats.toml { }; in toml.generate "hickory-dns.toml" cfg.settings
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.debug`

Log DEBUG, INFO, WARN and ERROR messages. This option is mutually exclusive with the `debug` option. If neither `quiet` nor `debug` are enabled, logging defaults to the INFO level.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.quiet`

Log ERROR level messages only. This option is mutually exclusive with the `debug` option. If neither `quiet` nor `debug` are enabled, logging defaults to the INFO level.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings`

Settings for hickory-dns. The options enumerated here are not exhaustive. Refer to upstream documentation for all available options:

- [Example settings](https://github.com/hickory-dns/hickory-dns/blob/main/tests/test-data/test_configs/example.toml)

**Type:** `open submodule of (TOML value)`

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings.directory`

The directory in which hickory-dns should look for .zone files, whenever zones aren't specified by absolute path.

**Type:** `string`

**Default:**

```nix
"/var/lib/hickory-dns"
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings.listen_addrs_ipv4`

List of ipv4 addresses on which to listen for DNS queries.

**Type:** `list of string`

**Default:**

```nix
[
  "0.0.0.0"
]
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings.listen_addrs_ipv6`

List of ipv6 addresses on which to listen for DNS queries.

**Type:** `list of string`

**Default:**

```nix
lib.optional config.networking.enableIPv6 "::0"
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings.listen_port`

Port to listen on (applies to all listen addresses).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
53
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings.zones`

List of zones to serve.

**Type:** `list of ((open submodule of (TOML value)) or string convertible to it)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings.zones.*.file`

Path to the .zone file. If not fully-qualified, this path will be interpreted relative to the `directory` option. If omitted, defaults to the value of the `zone` option suffixed with ".zone" when `zone_type` isn't External; otherwise, defaults to `null`.

**Type:** `null or absolute path or string`

**Default:**

```nix
if config.zone_type != "External" then "${config.zone}.zone" else null
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings.zones.*.zone`

Zone name, like "example.com", "localhost", or "0.0.127.in-addr.arpa".

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.settings.zones.*.zone_type`

One of:

- "Primary" (the master, authority for the zone).
- "Secondary" (the slave, replicated from the primary).
- "External" (a cached zone that queries other nameservers).

For more details about these zone types, consult the documentation for BIND, though note that hickory-dns supports only a subset of BIND's zone types: <https://bind9.readthedocs.io/en/v9_18_4/reference.html#type>

**Type:** `one of "Primary", "Secondary", "External"`

**Default:**

```nix
"Primary"
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)

## `services.hickory-dns.validateConfig`

Whether to validate the generated configuration with hickory-dns at build time. Disable this if the configuration references files unavailable during the build.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/hickory-dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hickory-dns.nix)
