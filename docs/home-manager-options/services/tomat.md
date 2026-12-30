---
title: "services.tomat"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/tomat.html"
license: "MIT"
options: 3
---

# services.tomat

## `services.tomat.enable`

Whether to enable Tomat Pomodoro server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/tomat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tomat.nix)

## `services.tomat.package`

The tomat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tomat
```

**Declared in:** [home-manager/modules/services/tomat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tomat.nix)

## `services.tomat.settings`

Tomat configuration written to `$XDG_CONFIG_HOME/tomat/config.toml` on Linux, or `~/Library/Application Support/tomat/config.toml` on Darwin. See <https://jolars.github.io/tomat/configuration/> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  notification = {
    enabled = true;
  };
  sound = {
    enabled = true;
  };
  timer = {
    auto_advance = false;
    break = 5;
    work = 25;
  };
}
```

**Declared in:** [home-manager/modules/services/tomat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tomat.nix)
