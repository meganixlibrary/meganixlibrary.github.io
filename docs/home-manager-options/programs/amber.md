---
title: "programs.amber"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/amber.html"
license: "MIT"
options: 4
---

# programs.amber

## `programs.amber.enable`

Whether to enable amber.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/amber.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amber.nix)

## `programs.amber.package`

The amber package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.amber
```

**Declared in:** [home-manager/modules/programs/amber.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amber.nix)

## `programs.amber.ambrSettings`

Configuration settings for amber's ambr tool. All the available options can be found here: <https://github.com/dalance/amber?tab=readme-ov-file#configurable-value>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  interactive = false;
  regex = true;
  row = true;
  statistics = true;
}
```

**Declared in:** [home-manager/modules/programs/amber.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amber.nix)

## `programs.amber.ambsSettings`

Configuration settings for amber's ambs tool. All the available options can be found here: <https://github.com/dalance/amber?tab=readme-ov-file#configurable-value>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  binary = true;
  column = true;
  recursive = false;
  skipped = true;
}
```

**Declared in:** [home-manager/modules/programs/amber.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amber.nix)
