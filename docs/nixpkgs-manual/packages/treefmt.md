---
title: "treefmt"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#treefmt"
license: "MIT"
---

# treefmt

[treefmt](https://github.com/numtide/treefmt) streamlines the process of applying formatters to your project, making it a breeze with just one command line.

The [`treefmt` package](https://search.nixos.org/packages?channel=unstable&show=treefmt) provides functions for configuring treefmt using the module system, which are [documented below](treefmt-functions.md), along with [their options](treefmt.md#options-reference).

Alternatively, treefmt can be configured using [treefmt-nix](https://github.com/numtide/treefmt-nix).

## Options Reference

The following attributes can be passed to [`withConfig`](treefmt-functions.md#pkgstreefmtwithconfig) or [`evalConfig`](treefmt-functions.md#pkgstreefmtevalconfig):

### `configFile`

The treefmt config file.

*Type:* absolute path

*Default:* generated from [`settings`](treefmt.md#settings)

*Declared by:*

- [`pkgs/by-name/tr/treefmt/modules/options.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/treefmt/modules/options.nix)

### `name`

Name to use for the wrapped treefmt package.

*Type:* string

*Default:*

```nix
"${getName package}-with-config"
```

*Declared by:*

- [`pkgs/by-name/tr/treefmt/modules/options.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/treefmt/modules/options.nix)

### `runtimeInputs`

Packages to include on treefmt's PATH.

*Type:* list of package

*Default:*

```nix
[ ]
```

*Declared by:*

- [`pkgs/by-name/tr/treefmt/modules/options.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/treefmt/modules/options.nix)

### `settings`

Settings used to build a treefmt config file.

*Type:* open submodule of (TOML value)

*Default:*

```nix
{ }
```

*Declared by:*

- [`pkgs/by-name/tr/treefmt/modules/settings.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/treefmt/modules/settings.nix)
