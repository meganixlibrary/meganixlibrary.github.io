---
title: "programs.nvchecker"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nvchecker.html"
license: "MIT"
options: 6
---

# programs.nvchecker

## `programs.nvchecker.enable`

Whether to enable nvchecker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nvchecker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nvchecker.nix)

## `programs.nvchecker.package`

The nvchecker package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.nvchecker
```

**Declared in:** [home-manager/modules/programs/nvchecker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nvchecker.nix)

## `programs.nvchecker.settings`

Configuration written to `$HOME/Library/Application Support/nvchecker/nvchecker.toml` (on Darwin) or `$XDG_CONFIG_HOME/nvchecker/nvchecker.toml` (otherwise). See <https://nvchecker.readthedocs.io/en/stable/usage.html#configuration-files> for the full list of options.

Environment variables and `~` are expanded, and relative paths are relative to `${config.home.homeDirectory}/Library/Application Support/nvchecker/nvchecker/` (on Darwin) or `${config.xdg.configHome}/nvchecker/` (otherwise).

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
__config__ = {
  oldver = "old_ver.json";
  newver = "new_ver.json";
};
```

**Example:**

```nix
{
  __config__ = {
    keyfile = "keyfile.toml";
    newver = "~/separately_placed_newver.json";
    oldver = "my_custom_oldver.json";
  };
  nvchecker = {
    github = "lilydjwg/nvchecker";
    source = "github";
  };
}
```

**Declared in:** [home-manager/modules/programs/nvchecker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nvchecker.nix)

## `programs.nvchecker.settings.__config__`

See <https://nvchecker.readthedocs.io/en/stable/usage.html#configuration-files>.

Environment variables and `~` are expanded, and relative paths are relative to `${config.home.homeDirectory}/Library/Application Support/nvchecker/nvchecker/` (on Darwin) or `${config.xdg.configHome}/nvchecker/` (otherwise).

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{
  oldver = "old_ver.json";
  newver = "new_ver.json";
};
```

**Declared in:** [home-manager/modules/programs/nvchecker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nvchecker.nix)

## `programs.nvchecker.settings.__config__.newver`

The file to store 'new' (i.e. available) versions in.

Environment variables and `~` are expanded, and relative paths are relative to `${config.home.homeDirectory}/Library/Application Support/nvchecker/nvchecker/` (on Darwin) or `${config.xdg.configHome}/nvchecker/` (otherwise).

**Type:** `path`

**Default:**

```nix
"new_ver.json"
```

**Declared in:** [home-manager/modules/programs/nvchecker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nvchecker.nix)

## `programs.nvchecker.settings.__config__.oldver`

The file to store 'old' (i.e. installed) version information in.

Environment variables and `~` are expanded, and relative paths are relative to `${config.home.homeDirectory}/Library/Application Support/nvchecker/nvchecker/` (on Darwin) or `${config.xdg.configHome}/nvchecker/` (otherwise).

**Type:** `path`

**Default:**

```nix
"old_ver.json"
```

**Declared in:** [home-manager/modules/programs/nvchecker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nvchecker.nix)
