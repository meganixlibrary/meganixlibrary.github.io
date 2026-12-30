---
title: "programs.sherlock"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sherlock.html"
license: "MIT"
options: 8
---

# programs.sherlock

## `programs.sherlock.enable`

Enable Sherlock, a fast and lightweight application launcher for Wayland.

See <https://github.com/Skxxtz/sherlock> for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sherlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sherlock.nix)

## `programs.sherlock.package`

The sherlock package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.sherlock-launcher
```

**Declared in:** [home-manager/modules/programs/sherlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sherlock.nix)

## `programs.sherlock.aliases`

Defines custom aliases.

Written to `sherlock_alias.json`.

See <https://github.com/Skxxtz/sherlock/blob/main/docs/aliases.md> for more information.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "NixOS Wiki" = {
    exec = "firefox https://wiki.nixos.org/w/index.php?search=%s";
    icon = "nixos";
    keywords = "nix wiki docs";
    name = "NixOS Wiki";
  };
}
```

**Declared in:** [home-manager/modules/programs/sherlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sherlock.nix)

## `programs.sherlock.ignore`

A list of desktop entry IDs to ignore.

Written to `sherlockignore`.

See <https://github.com/Skxxtz/sherlock/blob/main/docs/sherlockignore.md> for more information.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  hicolor-icon-theme.desktop
  user-dirs.desktop
''
```

**Declared in:** [home-manager/modules/programs/sherlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sherlock.nix)

## `programs.sherlock.launchers`

Defines fallback launchers.

Written to `fallback.json`.

See <https://github.com/Skxxtz/sherlock/blob/main/docs/launchers.md> for more information.

**Type:** `JSON value`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/sherlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sherlock.nix)

## `programs.sherlock.settings`

Configuration for Sherlock.

Written to `config.toml`.

See <https://github.com/Skxxtz/sherlock/blob/main/docs/config.md> for available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  max_results = 8;
  theme = "dark";
  width = 500;
}
```

**Declared in:** [home-manager/modules/programs/sherlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sherlock.nix)

## `programs.sherlock.style`

Custom CSS to style the Sherlock UI.

Written to `main.css`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  window {
    background-color: #2E3440;
  }
''
```

**Declared in:** [home-manager/modules/programs/sherlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sherlock.nix)

## `programs.sherlock.systemd.enable`

Whether to enable sherlock as a daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sherlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sherlock.nix)
