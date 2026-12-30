---
title: "services.ofono"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ofono"
license: "MIT"
options: 2
---

# services.ofono

## `services.ofono.enable`

Whether to enable Ofono.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ofono.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ofono.nix)

## `services.ofono.plugins`

The list of plugins to install.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.modem-manager-gui ]
```

**Declared in:** [nixos/modules/services/networking/ofono.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ofono.nix)
