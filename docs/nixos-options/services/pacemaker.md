---
title: "services.pacemaker"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pacemaker"
license: "MIT"
options: 2
---

# services.pacemaker

## `services.pacemaker.enable`

Whether to enable pacemaker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/pacemaker/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/pacemaker/default.nix)

## `services.pacemaker.package`

The pacemaker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pacemaker
```

**Declared in:** [nixos/modules/services/cluster/pacemaker/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/pacemaker/default.nix)
