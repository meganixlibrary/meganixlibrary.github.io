---
title: "programs.nncp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nncp"
license: "MIT"
options: 5
---

# programs.nncp

## `programs.nncp.enable`

Whether to enable NNCP (Node to Node copy) utilities and configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nncp.nix)

## `programs.nncp.package`

The nncp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nncp
```

**Declared in:** [nixos/modules/programs/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nncp.nix)

## `programs.nncp.group`

The group under which NNCP files shall be owned. Any member of this group may access the secret keys of this NNCP node.

**Type:** `string`

**Default:**

```nix
"uucp"
```

**Declared in:** [nixos/modules/programs/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nncp.nix)

## `programs.nncp.secrets`

A list of paths to NNCP configuration files that should not be in the Nix store. These files are layered on top of the values at [`programs.nncp.settings`](#programsnncpsettings).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/nncp.hjson"
]
```

**Declared in:** [nixos/modules/programs/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nncp.nix)

## `programs.nncp.settings`

NNCP configuration, see <http://www.nncpgo.org/Configuration.html>. At runtime these settings will be overlayed by the contents of [`programs.nncp.secrets`](#programsnncpsecrets) into the file `/run/nncp.hjson`. Node keypairs go in `secrets`, do not specify them in `settings` as they will be leaked into `/nix/store`!

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nncp.nix)
