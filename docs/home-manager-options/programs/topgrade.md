---
title: "programs.topgrade"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/topgrade.html"
license: "MIT"
options: 3
---

# programs.topgrade

## `programs.topgrade.enable`

Whether to enable topgrade.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/topgrade.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/topgrade.nix)

## `programs.topgrade.package`

The topgrade package to use.

**Type:** `package`

**Default:**

```nix
pkgs.topgrade
```

**Declared in:** [home-manager/modules/programs/topgrade.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/topgrade.nix)

## `programs.topgrade.settings`

Configuration written to `$XDG_CONFIG_HOME/topgrade.toml`.

See <https://github.com/r-darwish/topgrade/wiki/Step-list> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  commands = {
    "Run garbage collection on Nix store" = "nix-collect-garbage";
  };
  misc = {
    assume_yes = true;
    cleanup = true;
    disable = [
      "flutter"
      "node"
    ];
    set_title = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/topgrade.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/topgrade.nix)
