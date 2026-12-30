---
title: "<imports = [ pkgs.ktls-utils.services.default ]>"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=%3Cimports%20%3D%20%5B%20pkgs.ktls-utils.services.default%20%5D%3E"
license: "MIT"
options: 3
---

# \<imports = \[ pkgs.ktls-utils.services.default \]>

## `<imports = [ pkgs.ktls-utils.services.default ]>`

This is a [modular service](https://nixos.org/manual/nixos/unstable/#modular-services), which can be imported into a NixOS configuration using the [`system.services`](https://search.nixos.org/options?channel=unstable&show=system.services&query=modular+service) option.

**Type:** `submodule`

## `<imports = [ pkgs.ktls-utils.services.default ]>.tlshd.package`

Package to use for tlshd.

**Type:** `package`

**Default:**

The `ktls-utils` package that provided this module.

**Declared in:** [pkgs/by-name/kt/ktls-utils/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/kt/ktls-utils/service.nix)

## `<imports = [ pkgs.ktls-utils.services.default ]>.tlshd.settings`

Configuration for tlshd in INI format. See `tlshd.conf(5)` for available options.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "authenticate.server" = {
    "x509.certificate" = "/var/lib/tlshd/cert.pem";
    "x509.private_key" = "/var/lib/tlshd/key.pem";
    "x509.truststore" = "/var/lib/tlshd/truststore.pem";
  };
}
```

**Declared in:** [pkgs/by-name/kt/ktls-utils/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/kt/ktls-utils/service.nix)
