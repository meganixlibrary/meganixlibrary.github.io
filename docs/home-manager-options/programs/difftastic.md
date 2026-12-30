---
title: "programs.difftastic"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/difftastic.html"
license: "MIT"
options: 6
---

# programs.difftastic

## `programs.difftastic.enable`

Whether to enable difftastic, a structural diff tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/difftastic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/difftastic.nix)

## `programs.difftastic.package`

The difftastic package to use.

**Type:** `package`

**Default:**

```nix
pkgs.difftastic
```

**Declared in:** [home-manager/modules/programs/difftastic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/difftastic.nix)

## `programs.difftastic.git.enable`

Whether to enable git integration for difftastic.

When enabled, difftastic will be configured as git's external diff command, as a git difftool, or both, depending on the value of [`programs.difftastic.git.mode`](#programsdifftasticgitmode).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/difftastic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/difftastic.nix)

## `programs.difftastic.git.mode`

How difftastic integrates with git.

- `"external"`: set `diff.external` so `git diff` uses difftastic by default.
- `"difftool"`: only configure difftastic as a git difftool (`diff.tool` and `difftool.difftastic.cmd`), leaving `git diff` untouched.
- `"both"`: configure both `diff.external` and the difftool.

**Type:** `one of "external", "difftool", "both"`

**Default:**

```nix
"external"
```

**Example:**

```nix
"difftool"
```

**Declared in:** [home-manager/modules/programs/difftastic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/difftastic.nix)

## `programs.difftastic.jujutsu.enable`

Whether to enable jujutsu integration for difftastic.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/difftastic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/difftastic.nix)

## `programs.difftastic.options`

Configuration options for `difftastic`. See `difft --help`

**Type:** `attribute set of (string or signed integer or boolean or list of (string or signed integer or boolean))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  color = "always";
  sort-paths = true;
  tab-width = 8;
}
```

**Declared in:** [home-manager/modules/programs/difftastic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/difftastic.nix)
