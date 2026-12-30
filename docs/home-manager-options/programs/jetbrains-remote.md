---
title: "programs.jetbrains-remote"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/jetbrains-remote.html"
license: "MIT"
options: 2
---

# programs.jetbrains-remote

## `programs.jetbrains-remote.enable`

Whether to enable JetBrains remote development system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/jetbrains-remote.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jetbrains-remote.nix)

## `programs.jetbrains-remote.ides`

IDEs accessible to the JetBrains remote development system.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.jetbrains; [ clion pycharm ];
```

**Declared in:** [home-manager/modules/programs/jetbrains-remote.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jetbrains-remote.nix)
