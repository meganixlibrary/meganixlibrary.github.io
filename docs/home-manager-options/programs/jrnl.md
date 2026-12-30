---
title: "programs.jrnl"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/jrnl.html"
license: "MIT"
options: 3
---

# programs.jrnl

## `programs.jrnl.enable`

Whether to enable jrnl.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/jrnl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jrnl.nix)

## `programs.jrnl.package`

The jrnl package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.jrnl
```

**Declared in:** [home-manager/modules/programs/jrnl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jrnl.nix)

## `programs.jrnl.settings`

Configuration for the jrnl binary. Available configuration options are described in the jrnl documentation: <https://jrnl.sh/en/stable/reference-config-file/>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/jrnl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jrnl.nix)
