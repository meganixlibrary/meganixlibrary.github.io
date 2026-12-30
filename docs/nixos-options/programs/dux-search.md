---
title: "programs.dux-search"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.dux-search"
license: "MIT"
options: 4
---

# programs.dux-search

## `programs.dux-search.enable`

Whether to enable Dux Search, a fast filesystem search service with fuzzy matching.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-search.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-search.nix)

## `programs.dux-search.package`

The dux-search package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dux-search
```

**Declared in:** [nixos/modules/programs/dux-search.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-search.nix)

## `programs.dux-search.systemd.enable`

Whether to enable systemd user service for Dux Search.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-search.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-search.nix)

## `programs.dux-search.systemd.target`

The systemd target that will automatically start the Dux Search service.

By default, Dux Search starts with the user session (`default.target`). You can change this to `graphical-session.target` if you only want it to run in graphical sessions.

**Type:** `string`

**Default:**

```nix
"default.target"
```

**Declared in:** [nixos/modules/programs/dux-search.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-search.nix)
