---
title: "services.pantalaimon"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/pantalaimon.html"
license: "MIT"
options: 3
---

# services.pantalaimon

## `services.pantalaimon.enable`

Whether to enable Pantalaimon, an E2EE aware proxy daemon for matrix clients.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/pantalaimon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pantalaimon.nix)

## `services.pantalaimon.package`

The pantalaimon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pantalaimon
```

**Declared in:** [home-manager/modules/services/pantalaimon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pantalaimon.nix)

## `services.pantalaimon.settings`

Configuration written to `$XDG_CONFIG_HOME/pantalaimon/pantalaimon.conf`.

See <https://manpages.debian.org/unstable/pantalaimon/pantalaimon.5.en.html> or `pantalaimon(5)` for options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Default = {
    LogLevel = "Debug";
    SSL = true;
  };
  local-matrix = {
    Homeserver = "https://matrix.org";
    ListenAddress = "127.0.0.1";
    ListenPort = 8008;
  };
}
```

**Declared in:** [home-manager/modules/services/pantalaimon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pantalaimon.nix)
