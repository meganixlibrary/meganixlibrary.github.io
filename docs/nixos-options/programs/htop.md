---
title: "programs.htop"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.htop"
license: "MIT"
options: 3
---

# programs.htop

## `programs.htop.enable`

Whether to enable htop process monitor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/htop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/htop.nix)

## `programs.htop.package`

The htop package to use.

**Type:** `package`

**Default:**

```nix
pkgs.htop
```

**Declared in:** [nixos/modules/programs/htop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/htop.nix)

## `programs.htop.settings`

Extra global default configuration for htop which is read on first startup only. Htop subsequently uses ~/.config/htop/htoprc as configuration source.

**Type:** `attribute set of (string or signed integer or boolean or list of (string or signed integer or boolean))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  hide_kernel_threads = true;
  hide_userland_threads = true;
}
```

**Declared in:** [nixos/modules/programs/htop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/htop.nix)
