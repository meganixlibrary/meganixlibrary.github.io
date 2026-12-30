---
title: "programs.attic-client"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/attic-client.html"
license: "MIT"
options: 4
---

# programs.attic-client

## `programs.attic-client.enable`

Whether to enable the attic binary cache client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/attic-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/attic-client.nix)

## `programs.attic-client.package`

The attic-client package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.attic-client
```

**Declared in:** [home-manager/modules/programs/attic-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/attic-client.nix)

## `programs.attic-client.settings`

Configuration written to `$XDG_CONFIG_HOME/attic/config.toml`.

See <https://github.com/zhaofengli/attic> for the available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default-server = "myserver";
  servers.myserver = {
    endpoint = "https://myserver.org";
    token-file = "/run/secrets/attic-token";
  };
}
```

**Declared in:** [home-manager/modules/programs/attic-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/attic-client.nix)

## `programs.attic-client.watchStore`

Caches to push new store paths to via `attic watch-store`. Format: `server:cache` (or just `cache` to use the default server).

This relies on systemd and is only supported on Linux.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "mycacheserver:mycache"
]
```

**Declared in:** [home-manager/modules/programs/attic-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/attic-client.nix)
