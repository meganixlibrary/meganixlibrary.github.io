---
title: "programs.ion"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ion.html"
license: "MIT"
options: 4
---

# programs.ion

## `programs.ion.enable`

Whether to enable the Ion Shell. Compatible with Redox and Linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ion.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ion.nix)

## `programs.ion.package`

The ion package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ion
```

**Declared in:** [home-manager/modules/programs/ion.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ion.nix)

## `programs.ion.initExtra`

Ion script which is called during ion initialization.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/ion.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ion.nix)

## `programs.ion.shellAliases`

An attribute set that maps aliases (the top level attribute names in this option) to command strings or directly to build outputs.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  g = "git";
}
```

**Declared in:** [home-manager/modules/programs/ion.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ion.nix)
