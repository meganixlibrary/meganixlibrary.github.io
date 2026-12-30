---
title: "programs.ruff"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ruff.html"
license: "MIT"
options: 3
---

# programs.ruff

## `programs.ruff.enable`

Whether to enable ruff, an extremely fast Python linter and code formatter, written in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ruff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ruff.nix)

## `programs.ruff.package`

The ruff package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ruff
```

**Declared in:** [home-manager/modules/programs/ruff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ruff.nix)

## `programs.ruff.settings`

Ruff configuration. For available settings see <https://docs.astral.sh/ruff/settings>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  line-length = 100;
  lint = {
    ignore = [ ];
    select = [
      "E4"
      "E7"
      "E9"
      "F"
    ];
  };
  per-file-ignores = {
    "__init__.py" = [
      "F401"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/ruff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ruff.nix)
