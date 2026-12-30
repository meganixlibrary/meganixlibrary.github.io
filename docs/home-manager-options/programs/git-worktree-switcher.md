---
title: "programs.git-worktree-switcher"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/git-worktree-switcher.html"
license: "MIT"
options: 5
---

# programs.git-worktree-switcher

## `programs.git-worktree-switcher.enable`

Whether to enable git-worktree-switcher.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/git-worktree-switcher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-worktree-switcher.nix)

## `programs.git-worktree-switcher.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/git-worktree-switcher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-worktree-switcher.nix)

## `programs.git-worktree-switcher.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/git-worktree-switcher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-worktree-switcher.nix)

## `programs.git-worktree-switcher.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/git-worktree-switcher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-worktree-switcher.nix)

## `programs.git-worktree-switcher.package`

The git-worktree-switcher package to use.

**Type:** `package`

**Default:**

```nix
pkgs.git-worktree-switcher
```

**Declared in:** [home-manager/modules/programs/git-worktree-switcher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-worktree-switcher.nix)
