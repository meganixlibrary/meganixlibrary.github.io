---
title: "programs.poetry"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/poetry.html"
license: "MIT"
options: 3
---

# programs.poetry

## `programs.poetry.enable`

Whether to enable poetry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/poetry.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/poetry.nix)

## `programs.poetry.package`

The poetry package to use. May be used to install custom poetry plugins.

**Type:** `null or package`

**Default:**

```nix
pkgs.poetry
```

**Example:**

```nix
pkgs.poetry.withPlugins (ps: with ps; [ poetry-plugin-up ])
```

**Declared in:** [home-manager/modules/programs/poetry.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/poetry.nix)

## `programs.poetry.settings`

Configuration written to `$XDG_CONFIG_HOME/pypoetry/config.toml` on Linux or on Darwin if [`xdg.enable`](../xdg.md#xdgenable) is set, otherwise `$HOME/Library/Application Support/pypoetry/config.toml`. See <https://python-poetry.org/docs/configuration/> for more information.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  virtualenvs = {
    create = true;
    in-project = true;
  };
}
```

**Declared in:** [home-manager/modules/programs/poetry.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/poetry.nix)
