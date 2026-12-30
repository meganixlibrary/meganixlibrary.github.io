---
title: "programs.moor"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/moor.html"
license: "MIT"
options: 4
---

# programs.moor

## `programs.moor.enable`

Whether to enable moor, a modern pager for humans.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/moor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/moor.nix)

## `programs.moor.enableJujutsuIntegration`

Whether to enable Jujutsu integration for moor.

When enabled, moor will be configured as Jujutsu's pager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/moor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/moor.nix)

## `programs.moor.package`

The moor package to use.

**Type:** `package`

**Default:**

```nix
pkgs.moor
```

**Declared in:** [home-manager/modules/programs/moor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/moor.nix)

## `programs.moor.options`

Options to be set via `$MOOR`.

**Type:** `(list of string) or (attribute set of (boolean or signed integer or string or list of (boolean or signed integer or string))) convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
{
  no-linenumbers = true;
  no-statusbar = true;
  quit-if-one-screen = true;
}
```

**Declared in:** [home-manager/modules/programs/moor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/moor.nix)
