---
title: "programs.bacon"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/bacon.html"
license: "MIT"
options: 3
---

# programs.bacon

## `programs.bacon.enable`

Whether to enable bacon, a background rust code checker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bacon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bacon.nix)

## `programs.bacon.package`

The bacon package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.bacon
```

**Declared in:** [home-manager/modules/programs/bacon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bacon.nix)

## `programs.bacon.settings`

Bacon configuration written to either `Library/Application Support/org.dystroy.bacon/prefs.toml` (darwin) or `$XDG_CONFIG_HOME/bacon/prefs.toml`. For available settings see <https://dystroy.org/bacon/#global-preferences>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  jobs = {
    default = {
      command = [
        "cargo"
        "build"
        "--all-features"
        "--color"
        "always"
      ];
      need_stdout = true;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/bacon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bacon.nix)
