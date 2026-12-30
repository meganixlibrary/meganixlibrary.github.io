---
title: "programs.git-cliff"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/git-cliff.html"
license: "MIT"
options: 3
---

# programs.git-cliff

## `programs.git-cliff.enable`

Whether to enable git-cliff changelog generator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/git-cliff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-cliff.nix)

## `programs.git-cliff.package`

The git-cliff package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.git-cliff
```

**Declared in:** [home-manager/modules/programs/git-cliff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-cliff.nix)

## `programs.git-cliff.settings`

Configuration written to `$XDG_CONFIG_HOME/git-cliff/cliff.toml`. See <https://git-cliff.org/docs/configuration> for the documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  header = "Changelog";
  trim = true;
}
```

**Declared in:** [home-manager/modules/programs/git-cliff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-cliff.nix)
