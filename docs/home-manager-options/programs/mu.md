---
title: "programs.mu"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mu.html"
license: "MIT"
options: 3
---

# programs.mu

## `programs.mu.enable`

Whether to enable mu, a maildir indexer and searcher.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mu.nix)

## `programs.mu.package`

The mu package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mu
```

**Declared in:** [home-manager/modules/programs/mu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mu.nix)

## `programs.mu.home`

Directory to store Mu's database.

**Type:** `absolute path`

**Default:**

```nix
config.xdg.cacheHome + "/mu"
```

**Example:**

```nix
"\${config.home.homeDirectory}/Maildir/.mu"
```

**Declared in:** [home-manager/modules/programs/mu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mu.nix)
