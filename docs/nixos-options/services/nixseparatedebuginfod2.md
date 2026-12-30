---
title: "services.nixseparatedebuginfod2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nixseparatedebuginfod2"
license: "MIT"
options: 5
---

# services.nixseparatedebuginfod2

## `services.nixseparatedebuginfod2.enable`

Whether to enable nixseparatedebuginfod2, a debuginfod server providing source and debuginfo for nix packages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/nixseparatedebuginfod2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/nixseparatedebuginfod2.nix)

## `services.nixseparatedebuginfod2.package`

The nixseparatedebuginfod2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nixseparatedebuginfod2
```

**Declared in:** [nixos/modules/services/development/nixseparatedebuginfod2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/nixseparatedebuginfod2.nix)

## `services.nixseparatedebuginfod2.cacheExpirationDelay`

keep unused cache entries for this long. A number followed by a unit

**Type:** `string`

**Default:**

```nix
"1d"
```

**Declared in:** [nixos/modules/services/development/nixseparatedebuginfod2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/nixseparatedebuginfod2.nix)

## `services.nixseparatedebuginfod2.port`

port to listen

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1949
```

**Declared in:** [nixos/modules/services/development/nixseparatedebuginfod2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/nixseparatedebuginfod2.nix)

## `services.nixseparatedebuginfod2.substituters`

nix substituter to fetch debuginfo from. Either http/https/file substituters, or `local:` to use debuginfo present in the local store.

**Type:** `list of string`

**Default:**

```nix
[
  "local:"
  "https://cache.nixos.org"
]
```

**Declared in:** [nixos/modules/services/development/nixseparatedebuginfod2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/nixseparatedebuginfod2.nix)
