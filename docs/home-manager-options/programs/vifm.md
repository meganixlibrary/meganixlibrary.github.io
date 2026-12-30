---
title: "programs.vifm"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vifm.html"
license: "MIT"
options: 3
---

# programs.vifm

## `programs.vifm.enable`

Whether to enable vifm, a Vim-like file manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vifm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vifm.nix)

## `programs.vifm.package`

The vifm package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.vifm
```

**Declared in:** [home-manager/modules/programs/vifm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vifm.nix)

## `programs.vifm.extraConfig`

Extra lines added to the `$XDG_CONFIG_HOME/vifm/vifmrc` file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"mark h ~/"
```

**Declared in:** [home-manager/modules/programs/vifm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vifm.nix)
