---
title: "programs.command-not-found"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/command-not-found.html"
license: "MIT"
options: 2
---

# programs.command-not-found

## `programs.command-not-found.enable`

Whether to enable command-not-found hook for interactive shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/command-not-found](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/command-not-found)

## `programs.command-not-found.dbPath`

Absolute path to `programs.sqlite`. By default this file will be provided by your channel (nixexprs.tar.xz).

**Type:** `absolute path`

**Default:**

```nix
"/nix/var/nix/profiles/per-user/root/channels/nixos/programs.sqlite"
```

**Declared in:** [home-manager/modules/programs/command-not-found](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/command-not-found)
