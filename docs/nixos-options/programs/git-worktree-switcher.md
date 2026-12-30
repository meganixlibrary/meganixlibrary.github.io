---
title: "programs.git-worktree-switcher"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.git-worktree-switcher"
license: "MIT"
options: 2
---

# programs.git-worktree-switcher

## `programs.git-worktree-switcher.enable`

Whether to enable git-worktree-switcher, switch between git worktrees with speed..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/git-worktree-switcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git-worktree-switcher.nix)

## `programs.git-worktree-switcher.package`

The git-worktree-switcher package to use.

**Type:** `package`

**Default:**

```nix
pkgs.git-worktree-switcher
```

**Declared in:** [nixos/modules/programs/git-worktree-switcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git-worktree-switcher.nix)
