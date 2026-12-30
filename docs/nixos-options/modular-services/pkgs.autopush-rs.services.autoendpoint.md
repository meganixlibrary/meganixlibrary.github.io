---
title: "<imports = [ pkgs.autopush-rs.services.autoendpoint ]>"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=%3Cimports%20%3D%20%5B%20pkgs.autopush-rs.services.autoendpoint%20%5D%3E"
license: "MIT"
options: 4
---

# \<imports = \[ pkgs.autopush-rs.services.autoendpoint \]>

## `<imports = [ pkgs.autopush-rs.services.autoendpoint ]>`

This is a [modular service](https://nixos.org/manual/nixos/unstable/#modular-services), which can be imported into a NixOS configuration using the [`system.services`](https://search.nixos.org/options?channel=unstable&show=system.services&query=modular+service) option.

**Type:** `submodule`

## `<imports = [ pkgs.autopush-rs.services.autoendpoint ]>.autoendpoint.package`

The autopush-rs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.autopush-rs
```

**Declared in:** [pkgs/by-name/au/autopush-rs/service-autoendpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/au/autopush-rs/service-autoendpoint.nix)

## `<imports = [ pkgs.autopush-rs.services.autoendpoint ]>.autoendpoint.settings`

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [pkgs/by-name/au/autopush-rs/service-autoendpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/au/autopush-rs/service-autoendpoint.nix)

## `<imports = [ pkgs.autopush-rs.services.autoendpoint ]>.autoendpoint.settings.db_dsn`

Endpoint of the database server.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
redis+socket://${config.services.redis.servers.autopush-rs.port}
```

**Declared in:** [pkgs/by-name/au/autopush-rs/service-autoendpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/au/autopush-rs/service-autoendpoint.nix)
