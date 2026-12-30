---
title: "programs.dublin-traceroute"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.dublin-traceroute"
license: "MIT"
options: 2
---

# programs.dublin-traceroute

## `programs.dublin-traceroute.enable`

Whether to enable dublin-traceroute (including setcap wrapper).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dublin-traceroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dublin-traceroute.nix)

## `programs.dublin-traceroute.package`

The dublin-traceroute package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dublin-traceroute
```

**Declared in:** [nixos/modules/programs/dublin-traceroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dublin-traceroute.nix)
