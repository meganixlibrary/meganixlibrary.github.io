---
title: "programs.jujutsu"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/jujutsu.html"
license: "MIT"
options: 4
---

# programs.jujutsu

## `programs.jujutsu.enable`

Whether to enable a Git-compatible DVCS that is both simple and powerful.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/jujutsu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jujutsu.nix)

## `programs.jujutsu.package`

The jujutsu package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.jujutsu
```

**Declared in:** [home-manager/modules/programs/jujutsu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jujutsu.nix)

## `programs.jujutsu.ediff`

Enable ediff as a merge tool

**Type:** `boolean`

**Default:**

```nix
config.programs.emacs.enable
```

**Declared in:** [home-manager/modules/programs/jujutsu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jujutsu.nix)

## `programs.jujutsu.settings`

Options to add to the `config.toml` file. See <https://github.com/martinvonz/jj/blob/main/docs/config.md> for options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user = {
    email = "jdoe@example.org";
    name = "John Doe";
  };
}
```

**Declared in:** [home-manager/modules/programs/jujutsu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jujutsu.nix)
