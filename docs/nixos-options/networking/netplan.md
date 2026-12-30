---
title: "networking.netplan"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.netplan"
license: "MIT"
options: 3
---

# networking.netplan

## `networking.netplan.enable`

Whether to enable Whether to enable the netplan-configure service at boot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netplan.nix)

## `networking.netplan.package`

The netplan package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netplan
```

**Declared in:** [nixos/modules/services/networking/netplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netplan.nix)

## `networking.netplan.configFiles`

Netplan YAML configuration files to write under /etc/netplan/

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    "10-example.yaml" = \'\'
       ---
       network:
         version: 2
         dummy-devices:
           example:
             addresses: ["fd00::feed:cafe/32"]
       \'\'
  }
''
```

**Declared in:** [nixos/modules/services/networking/netplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netplan.nix)
