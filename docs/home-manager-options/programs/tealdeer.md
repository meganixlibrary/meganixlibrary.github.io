---
title: "programs.tealdeer"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tealdeer.html"
license: "MIT"
options: 7
---

# programs.tealdeer

## `programs.tealdeer.enable`

Whether to enable Tealdeer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tealdeer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tealdeer.nix)

## `programs.tealdeer.enableAutoUpdates`

Whether to enable Auto updates.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tealdeer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tealdeer.nix)

## `programs.tealdeer.package`

The tealdeer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tealdeer
```

**Declared in:** [home-manager/modules/programs/tealdeer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tealdeer.nix)

## `programs.tealdeer.settings`

Configuration written to `$XDG_CONFIG_HOME/tealdeer/config.toml`. See <https://docs.tealdeer.org/stable/config.html> for more information.

> **Note:** `tealdeeer` versions before `1.9.0` on Darwin used to read the config from `$HOME/Library/Application Support/tealdeer/config.toml`. In newer versions it respects the XDG directories and uses `Library/Application Support` only as fallback.

**Type:** `null or (open submodule of (TOML value))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  display = {
    compact = false;
    use_pager = true;
  };
  updates = {
    auto_update = false;
  };
};
```

**Declared in:** [home-manager/modules/programs/tealdeer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tealdeer.nix)

## `programs.tealdeer.settings.updates`

Tealdeer can refresh the cache automatically when it is outdated. This behavior can be configured in the updates section.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/tealdeer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tealdeer.nix)

## `programs.tealdeer.settings.updates.auto_update`

Whether to enable auto-update.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tealdeer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tealdeer.nix)

## `programs.tealdeer.settings.updates.auto_update_interval_hours`

Duration, since the last cache update, after which the cache will be refreshed. This parameter is ignored if `auto_update` is set to `false`.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
720
```

**Example:**

```nix
24
```

**Declared in:** [home-manager/modules/programs/tealdeer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tealdeer.nix)
