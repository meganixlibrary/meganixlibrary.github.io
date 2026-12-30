---
title: "programs.oddjobd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.oddjobd"
license: "MIT"
options: 2
---

# programs.oddjobd

## `programs.oddjobd.enable`

Whether to enable oddjob, a D-Bus service which runs odd jobs on behalf of client applications.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/oddjobd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/oddjobd.nix)

## `programs.oddjobd.package`

The oddjob package to use.

**Type:** `package`

**Default:**

```nix
pkgs.oddjob
```

**Declared in:** [nixos/modules/programs/oddjobd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/oddjobd.nix)
