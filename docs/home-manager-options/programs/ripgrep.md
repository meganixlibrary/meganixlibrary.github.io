---
title: "programs.ripgrep"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ripgrep.html"
license: "MIT"
options: 3
---

# programs.ripgrep

## `programs.ripgrep.enable`

Whether to enable Ripgrep.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ripgrep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep.nix)

## `programs.ripgrep.package`

The ripgrep package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ripgrep
```

**Declared in:** [home-manager/modules/programs/ripgrep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep.nix)

## `programs.ripgrep.arguments`

List of arguments to pass to ripgrep. Each item is given to ripgrep as a single command line argument verbatim.

See <https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md#configuration-file> for an example configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--max-columns-preview"
  "--colors=line:style:bold"
]
```

**Declared in:** [home-manager/modules/programs/ripgrep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep.nix)
