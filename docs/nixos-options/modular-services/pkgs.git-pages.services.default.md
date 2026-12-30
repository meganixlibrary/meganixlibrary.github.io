---
title: "<imports = [ pkgs.git-pages.services.default ]>"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=%3Cimports%20%3D%20%5B%20pkgs.git-pages.services.default%20%5D%3E"
license: "MIT"
options: 4
---

# \<imports = \[ pkgs.git-pages.services.default \]>

## `<imports = [ pkgs.git-pages.services.default ]>`

This is a [modular service](https://nixos.org/manual/nixos/unstable/#modular-services), which can be imported into a NixOS configuration using the [`system.services`](https://search.nixos.org/options?channel=unstable&show=system.services&query=modular+service) option.

**Type:** `submodule`

## `<imports = [ pkgs.git-pages.services.default ]>.git-pages.package`

Package to use for git-pages

**Type:** `package`

**Default:**

```nix
"The git-pages package that provided this module."
```

**Declared in:** [pkgs/by-name/gi/git-pages/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gi/git-pages/service.nix)

## `<imports = [ pkgs.git-pages.services.default ]>.git-pages.secretFile`

File that contains secrets for the git-pages config. If values in this file are set, any options specified take priority over the options set in `git-pages.settings`.

> **Note:** See the [git-pages documentation](https://git-pages.org/running-a-server/#configuration) on secrets and environment variables.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [pkgs/by-name/gi/git-pages/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gi/git-pages/service.nix)

## `<imports = [ pkgs.git-pages.services.default ]>.git-pages.settings`

Settings to set in config.toml.

> **Note:** See the [git-pages documentation](https://git-pages.org/running-a-server/#configuration) on configuring the server.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [pkgs/by-name/gi/git-pages/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/gi/git-pages/service.nix)
