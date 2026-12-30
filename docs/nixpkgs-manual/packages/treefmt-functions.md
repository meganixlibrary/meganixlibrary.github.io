---
title: "Functions Reference"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-functions-library-treefmt"
license: "MIT"
---

# Functions Reference

## `pkgs.treefmt.evalConfig`

Evaluate a treefmt configuration.

### Type

```
Module -> Configuration
```

### Inputs

- `module`

  A treefmt module. See [options reference](treefmt.md#options-reference).

Located at [pkgs/by-name/tr/treefmt/lib.nix:21](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/treefmt/lib.nix#L21) in `<nixpkgs>`.

## `pkgs.treefmt.withConfig`

Wrap treefmt, configured using structured settings.

### Check

The resulting package has a `check` attribute of type `Path -> Derivation`. The derivation returned will only build if the path supplied is already formatted correctly.

```
{ pkgs }:
let
  myTreefmt = pkgs.treefmt.withConfig ./treefmt-config.nix;
  project = ../.;
in
myTreefmt.check project
```

### Type

```
Module -> Derivation
```

### Inputs

- `module`

  A treefmt module. See [options reference](treefmt.md#options-reference).

Located at [pkgs/by-name/tr/treefmt/lib.nix:68](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/treefmt/lib.nix#L68) in `<nixpkgs>`.

## `pkgs.treefmt.buildConfig`

Build a treefmt config file from structured settings.

### Type

```
Module -> Derivation
```

### Inputs

- `settings`

  A settings module, used to build a treefmt config file. See [`settings` option reference](treefmt.md#settings).

Located at [pkgs/by-name/tr/treefmt/lib.nix:93](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/by-name/tr/treefmt/lib.nix#L93) in `<nixpkgs>`.
