---
title: "programs.mypy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mypy.html"
license: "MIT"
options: 3
---

# programs.mypy

## `programs.mypy.enable`

Whether to enable mypy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mypy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mypy.nix)

## `programs.mypy.package`

The mypy package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mypy
```

**Declared in:** [home-manager/modules/programs/mypy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mypy.nix)

## `programs.mypy.settings`

Configuration written to `$XDG_CONFIG_HOME/mypy/config`.

See <https://mypy.readthedocs.io/en/stable/config_file.html> for more information.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mypy = {
    warn_return_any = true;
    warn_unused_configs = true;
  };
}
```

**Declared in:** [home-manager/modules/programs/mypy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mypy.nix)
