---
title: "services.foldingathome"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.foldingathome"
license: "MIT"
options: 6
---

# services.foldingathome

## `services.foldingathome.enable`

Whether to enable Folding@home client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/computing/foldingathome/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/foldingathome/client.nix)

## `services.foldingathome.package`

The fahclient package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fahclient
```

**Declared in:** [nixos/modules/services/computing/foldingathome/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/foldingathome/client.nix)

## `services.foldingathome.daemonNiceLevel`

Daemon process priority for FAHClient. 0 is the default Unix process priority, 19 is the lowest.

**Type:** `integer between -20 and 19 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/computing/foldingathome/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/foldingathome/client.nix)

## `services.foldingathome.extraArgs`

Extra startup options for the FAHClient. Run `fah-client --help` to find all the available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/computing/foldingathome/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/foldingathome/client.nix)

## `services.foldingathome.team`

The team ID associated with the reported computation results. This will be used in the ranking statistics.

By default, use the NixOS folding@home team ID is being used.

**Type:** `signed integer`

**Default:**

```nix
236565
```

**Declared in:** [nixos/modules/services/computing/foldingathome/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/foldingathome/client.nix)

## `services.foldingathome.user`

The user associated with the reported computation results. This will be used in the ranking statistics.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/computing/foldingathome/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/foldingathome/client.nix)
