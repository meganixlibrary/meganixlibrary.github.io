---
title: "services.hoogle"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hoogle"
license: "MIT"
options: 7
---

# services.hoogle

## `services.hoogle.enable`

Whether to enable Haskell documentation server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/hoogle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/hoogle.nix)

## `services.hoogle.packages`

The Haskell packages to generate documentation for.

The option value is a function that takes the package set specified in the `haskellPackages` option as its sole parameter and returns a list of packages.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
hp: []
```

**Example:**

```nix
hp: with hp; [ text lens ]
```

**Declared in:** [nixos/modules/services/development/hoogle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/hoogle.nix)

## `services.hoogle.extraOptions`

Additional command-line arguments to pass to `hoogle server`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-security-headers"
]
```

**Declared in:** [nixos/modules/services/development/hoogle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/hoogle.nix)

## `services.hoogle.haskellPackages`

Which haskell package set to use.

**Type:** `attribute set`

**Default:**

```nix
pkgs.haskellPackages
```

**Declared in:** [nixos/modules/services/development/hoogle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/hoogle.nix)

## `services.hoogle.home`

Url for hoogle logo

**Type:** `string`

**Default:**

```nix
"https://hoogle.haskell.org"
```

**Declared in:** [nixos/modules/services/development/hoogle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/hoogle.nix)

## `services.hoogle.host`

Set the host to bind on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/development/hoogle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/hoogle.nix)

## `services.hoogle.port`

Port number Hoogle will be listening to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/development/hoogle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/hoogle.nix)
