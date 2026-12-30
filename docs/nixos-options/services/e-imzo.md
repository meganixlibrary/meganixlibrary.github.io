---
title: "services.e-imzo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.e-imzo"
license: "MIT"
options: 2
---

# services.e-imzo

## `services.e-imzo.enable`

Whether to enable E-IMZO.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/e-imzo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/e-imzo.nix)

## `services.e-imzo.package`

The e-imzo package to use. Official mirror deletes old versions as soon as they release new one. Feel free to use either unstable or your own custom e-imzo package and ping maintainer.

**Type:** `package`

**Default:**

```nix
pkgs.e-imzo
```

**Declared in:** [nixos/modules/services/security/e-imzo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/e-imzo.nix)
