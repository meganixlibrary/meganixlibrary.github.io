---
title: "programs.pgcli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pgcli.html"
license: "MIT"
options: 3
---

# programs.pgcli

## `programs.pgcli.enable`

Whether to enable pgcli.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pgcli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pgcli.nix)

## `programs.pgcli.package`

The pgcli package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.pgcli
```

**Declared in:** [home-manager/modules/programs/pgcli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pgcli.nix)

## `programs.pgcli.settings`

Configuration written to `$XDG_CONFIG_HOME/pgcli/config`. See <https://www.pgcli.com/config> for more information.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  main = {
    smart_completion = true;
    vi = true;
  };
  "named queries" = {
    simple = "select * from abc where a is not Null";
  };
}
```

**Declared in:** [home-manager/modules/programs/pgcli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pgcli.nix)
