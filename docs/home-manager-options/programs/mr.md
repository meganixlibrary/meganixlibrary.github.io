---
title: "programs.mr"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mr.html"
license: "MIT"
options: 3
---

# programs.mr

## `programs.mr.enable`

Whether to enable mr, a tool to manage all your version control repositories.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mr.nix)

## `programs.mr.package`

The mr package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mr
```

**Declared in:** [home-manager/modules/programs/mr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mr.nix)

## `programs.mr.settings`

Configuration written to `$HOME/.mrconfig` See <https://myrepos.branchable.com/> for an example configuration.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ".local/share/password-store" = {
    checkout = "git clone git@github.com:myuser/password-store.git";
  };
  foo = {
    checkout = "git clone git@github.com:joeyh/foo.git";
    update = "git pull --rebase";
  };
}
```

**Declared in:** [home-manager/modules/programs/mr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mr.nix)
