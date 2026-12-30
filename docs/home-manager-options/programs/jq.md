---
title: "programs.jq"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/jq.html"
license: "MIT"
options: 3
---

# programs.jq

## `programs.jq.enable`

Whether to enable the jq command-line JSON processor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/jq.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jq.nix)

## `programs.jq.package`

The jq package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.jq
```

**Declared in:** [home-manager/modules/programs/jq.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jq.nix)

## `programs.jq.colors`

The colors used in colored JSON output, or null to use the defaults.

See the [Colors section](https://jqlang.github.io/jq/manual/#Colors) of the jq manual.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  arrays = "1;35";
  false = "0;31";
  null = "1;30";
  numbers = "0;36";
  objectKeys = "1;34";
  objects = "1;37";
  strings = "0;33";
  true = "0;32";
}
```

**Declared in:** [home-manager/modules/programs/jq.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jq.nix)
