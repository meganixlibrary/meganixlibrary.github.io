---
title: "programs.arf"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/arf.html"
license: "MIT"
options: 3
---

# programs.arf

## `programs.arf.enable`

Whether to enable arf, a modern R console.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/arf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/arf.nix)

## `programs.arf.package`

The arf package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.arf
```

**Declared in:** [home-manager/modules/programs/arf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/arf.nix)

## `programs.arf.settings`

Configuration written to `$XDG_CONFIG_HOME/arf/arf.toml` on Linux or `$HOME/Library/Application Support/arf/arf.toml` on Darwin. See <https://github.com/eitsupi/arf/blob/main/docs/configuration.md> for all available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  editor = {
    auto_suggestions = "cwd";
    key_map = {
      alt-a = " <- ";
      alt-l = "\\(x) ";
      alt-p = ''
         |>
      '';
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/arf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/arf.nix)
