---
title: "programs.kubeswitch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.kubeswitch"
license: "MIT"
options: 3
---

# programs.kubeswitch

## `programs.kubeswitch.enable`

Whether to enable kubeswitch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/kubeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kubeswitch.nix)

## `programs.kubeswitch.package`

The kubeswitch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kubeswitch
```

**Declared in:** [nixos/modules/programs/kubeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kubeswitch.nix)

## `programs.kubeswitch.commandName`

The name of the command to use

**Type:** `string`

**Default:**

```nix
"kswitch"
```

**Declared in:** [nixos/modules/programs/kubeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kubeswitch.nix)
