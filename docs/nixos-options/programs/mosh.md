---
title: "programs.mosh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.mosh"
license: "MIT"
options: 4
---

# programs.mosh

## `programs.mosh.enable`

Whether to enable mosh.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/mosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mosh.nix)

## `programs.mosh.package`

The mosh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mosh
```

**Declared in:** [nixos/modules/programs/mosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mosh.nix)

## `programs.mosh.openFirewall`

Whether to automatically open the necessary ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/mosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mosh.nix)

## `programs.mosh.withUtempter`

Whether to enable libutempter for mosh.

This is required so that mosh can write to /var/run/utmp (which can be queried with `who` to display currently connected user sessions). Note, this will add a guid wrapper for the group utmp!

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/mosh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mosh.nix)
