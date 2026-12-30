---
title: "programs.nix-init"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nix-init.html"
license: "MIT"
options: 3
---

# programs.nix-init

## `programs.nix-init.enable`

Whether to enable nix-init.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nix-init.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-init.nix)

## `programs.nix-init.package`

The nix-init package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.nix-init
```

**Declared in:** [home-manager/modules/programs/nix-init.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-init.nix)

## `programs.nix-init.settings`

Configuration written to `$XDG_CONFIG_HOME/nix-init/config.toml`. See <https://github.com/nix-community/nix-init#configuration> for the full list of options.

These settings are stored in the world-readable Nix store. For `access-tokens`, use a `command` or a `file` entry to retrieve the token at runtime instead of putting a literal token in this option. Specify token file paths as strings, as in the example, so Nix does not copy the token file into the store.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  maintainers = [
    "figsoda"
  ];
  nixpkgs = "<nixpkgs>";
  commit = true;
  access-tokens = {
    "github.com" = {
      file = "/path/to/github/token";
    };
    "gitlab.com" = {
      command = [
        "secret-tool"
        "or"
        "whatever"
        "you"
        "use"
      ];
    };
    "gitlab.gnome.org" = {
      file = "/path/to/api/token";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/nix-init.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-init.nix)
