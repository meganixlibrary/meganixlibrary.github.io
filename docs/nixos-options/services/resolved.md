---
title: "services.resolved"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.resolved"
license: "MIT"
options: 8
---

# services.resolved

## `services.resolved.enable`

Whether to enable the Systemd DNS resolver daemon (systemd-resolved).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)

## `services.resolved.dnsDelegates`

dns-delegate files to be created. See `systemd.dns-delegate(5)` for more info.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)

## `services.resolved.dnsDelegates.<name>.Delegate`

Settings option for systemd dns-delegate files. See `systemd.dns-delegate(5)` for all available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)

## `services.resolved.settings.Resolve`

Settings option for systemd-resolved. See [`resolved.conf(5)`](https://www.freedesktop.org/software/systemd/man/resolved.conf.html) for all available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)

## `services.resolved.settings.Resolve.DNS`

List of IP addresses to query as recursive DNS resolvers.

**Type:** `systemd option`

**Default:**

```nix
config.networking.nameservers
```

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)

## `services.resolved.settings.Resolve.DNSOverTLS`

Whether to use TLS encryption for DNS queries. Requires nameservers that support DNS-over-TLS.

**Type:** `systemd option`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)

## `services.resolved.settings.Resolve.DNSSEC`

Whether to validate DNSSEC for DNS lookups.

**Type:** `systemd option`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)

## `services.resolved.settings.Resolve.Domains`

List of search domains used to complete unqualified name lookups.

**Type:** `systemd option`

**Default:**

```nix
config.networking.search
```

**Example:**

```nix
[
  "scope.example.com"
  "example.com"
]
```

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)
