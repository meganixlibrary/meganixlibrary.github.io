---
title: "programs.papis"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/papis.html"
license: "MIT"
options: 7
---

# programs.papis

## `programs.papis.enable`

Whether to enable papis.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/papis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/papis.nix)

## `programs.papis.package`

The papis package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.papis
```

**Declared in:** [home-manager/modules/programs/papis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/papis.nix)

## `programs.papis.libraries`

Attribute set of papis libraries.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/papis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/papis.nix)

## `programs.papis.libraries.<name>.isDefault`

Whether this is a default library.

For papis to function without explicit library selection (i.e. without `-l <library>` or `--pick-lib` flags) there must be a default library defined.

Note this can be also defined (or overridden) on a local `$(pwd)/.papis.config` or via python `$XDG_CONFIG_HOME/papis/config.py` config file.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/papis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/papis.nix)

## `programs.papis.libraries.<name>.name`

This library's name.

**Type:** `string` (read only)

**Default:**

```nix
"‹name›"
```

**Declared in:** [home-manager/modules/programs/papis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/papis.nix)

## `programs.papis.libraries.<name>.settings`

Configuration for this library.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dir = "~/papers/";
}
```

**Declared in:** [home-manager/modules/programs/papis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/papis.nix)

## `programs.papis.settings`

Configuration written to `$XDG_CONFIG_HOME/papis/config`. See <https://papis.readthedocs.io/en/latest/configuration.html> for supported values.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  editor = "nvim";
  file-browser = "ranger"
  add-edit = true;
}
```

**Declared in:** [home-manager/modules/programs/papis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/papis.nix)
