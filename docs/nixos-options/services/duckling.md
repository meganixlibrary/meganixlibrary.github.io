---
title: "services.duckling"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.duckling"
license: "MIT"
options: 2
---

# services.duckling

## `services.duckling.enable`

Whether to enable duckling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/duckling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/duckling.nix)

## `services.duckling.port`

Port on which duckling will run.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/duckling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/duckling.nix)
