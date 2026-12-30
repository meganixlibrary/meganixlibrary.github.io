---
title: "<imports = [ pkgs.trailbase.services.default ]>"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=%3Cimports%20%3D%20%5B%20pkgs.trailbase.services.default%20%5D%3E"
license: "MIT"
options: 5
---

# \<imports = \[ pkgs.trailbase.services.default \]>

## `<imports = [ pkgs.trailbase.services.default ]>`

This is a [modular service](https://nixos.org/manual/nixos/unstable/#modular-services), which can be imported into a NixOS configuration using the [`system.services`](https://search.nixos.org/options?channel=unstable&show=system.services&query=modular+service) option.

**Type:** `submodule`

## `<imports = [ pkgs.trailbase.services.default ]>.trailbase.package`

Package to use for TrailBase.

**Type:** `package`

**Default:**

```nix
"The package that provided this module."
```

**Declared in:** [pkgs/by-name/tr/trailbase/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/trailbase/service.nix)

## `<imports = [ pkgs.trailbase.services.default ]>.trailbase.address`

Authority (`<host>:<port>`) the HTTP server binds to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:4000"
```

**Example:**

```nix
"0.0.0.0:4000"
```

**Declared in:** [pkgs/by-name/tr/trailbase/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/trailbase/service.nix)

## `<imports = [ pkgs.trailbase.services.default ]>.trailbase.depot`

Directory for runtime files including the databases.

**Type:** `string`

**Default:**

```nix
"/var/lib/trailbase"
```

**Declared in:** [pkgs/by-name/tr/trailbase/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/trailbase/service.nix)

## `<imports = [ pkgs.trailbase.services.default ]>.trailbase.extraArgs`

Extra arguments to pass to `trail run`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [pkgs/by-name/tr/trailbase/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/trailbase/service.nix)
