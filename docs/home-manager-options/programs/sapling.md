---
title: "programs.sapling"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sapling.html"
license: "MIT"
options: 6
---

# programs.sapling

## `programs.sapling.enable`

Whether to enable Sapling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sapling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sapling.nix)

## `programs.sapling.package`

The sapling package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.sapling
```

**Declared in:** [home-manager/modules/programs/sapling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sapling.nix)

## `programs.sapling.aliases`

Sapling aliases to define.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/sapling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sapling.nix)

## `programs.sapling.extraConfig`

Additional configuration to add.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/sapling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sapling.nix)

## `programs.sapling.userEmail`

Default user email to use.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sapling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sapling.nix)

## `programs.sapling.userName`

Default user name to use.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sapling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sapling.nix)
