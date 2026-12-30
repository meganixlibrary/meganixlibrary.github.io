---
title: "services.strongswan-swanctl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.strongswan-swanctl"
license: "MIT"
options: 4
---

# services.strongswan-swanctl

**Parts of this page:**

- [services.strongswan-swanctl.swanctl](strongswan-swanctl/swanctl.md): 167 options on 3 pages

## `services.strongswan-swanctl.enable`

Whether to enable strongswan-swanctl service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.package`

The strongswan package to use.

**Type:** `package`

**Default:**

```nix
pkgs.strongswan
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.includes`

Extra configuration files to include in the swanctl configuration. This can be used to provide secret values from outside the nix store.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.strongswan.extraConfig`

Contents of the `strongswan.conf` file.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)
