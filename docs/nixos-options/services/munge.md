---
title: "services.munge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.munge"
license: "MIT"
options: 2
---

# services.munge

## `services.munge.enable`

Whether to enable munge service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/munge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/munge.nix)

## `services.munge.password`

The path to a daemon's secret key.

**Type:** `absolute path`

**Default:**

```nix
"/etc/munge/munge.key"
```

**Declared in:** [nixos/modules/services/security/munge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/munge.nix)
