---
title: "programs.acd-cli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/acd-cli.html"
license: "MIT"
options: 6
---

# programs.acd-cli

## `programs.acd-cli.enable`

Whether to enable acd-cli.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/acd-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/acd-cli.nix)

## `programs.acd-cli.package`

The acd-cli package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.acd-cli
```

**Declared in:** [home-manager/modules/programs/acd-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/acd-cli.nix)

## `programs.acd-cli.cacheSettings`

Cache configuration settings for acd-cli. All the available options can be found here: <https://acd-cli.readthedocs.io/en/latest/configuration.html#cache-ini>.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  blacklist = {
    folders = [ ];
  };
  sqlite = {
    busy_timeout = 30000;
    filename = "nodes.db";
    journal_mode = "wal";
  };
}
```

**Declared in:** [home-manager/modules/programs/acd-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/acd-cli.nix)

## `programs.acd-cli.cliSettings`

CLI configuration settings for acd-cli. All the available options can be found here: <https://acd-cli.readthedocs.io/en/latest/configuration.html#acd-cli-ini>.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  download = {
    keep_corrupt = false;
    keep_incomplete = true;
  };
  upload = {
    timeout_wait = 10;
  };
}
```

**Declared in:** [home-manager/modules/programs/acd-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/acd-cli.nix)

## `programs.acd-cli.clientSettings`

Client configuration settings for acd-cli. All the available options can be found here: <https://acd-cli.readthedocs.io/en/latest/configuration.html#acd-client-ini>.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  endpoints = {
    filename = "endpoint_data";
    validity_duration = 259200;
  };
  transfer = {
    chunk_retries = 1;
    connection_timeout = 30;
    dl_chunk_size = 524288000;
    fs_chunk_size = 131072;
    idle_timeout = 60;
  };
}
```

**Declared in:** [home-manager/modules/programs/acd-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/acd-cli.nix)

## `programs.acd-cli.fuseSettings`

FUSE configuration settings for acd-cli. All the available options can be found here: <https://acd-cli.readthedocs.io/en/latest/configuration.html#fuse-ini>.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  fs = {
    block_size = 512;
  };
  read = {
    open_chunk_limit = 10;
  };
  write = {
    buffer_size = 32;
    timeout = 30;
  };
}
```

**Declared in:** [home-manager/modules/programs/acd-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/acd-cli.nix)
