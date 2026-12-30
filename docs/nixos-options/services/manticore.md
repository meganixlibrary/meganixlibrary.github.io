---
title: "services.manticore"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.manticore"
license: "MIT"
options: 3
---

# services.manticore

## `services.manticore.enable`

Whether to enable Manticoresearch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/manticore.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/manticore.nix)

## `services.manticore.package`

The manticoresearch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.manticoresearch
```

**Declared in:** [nixos/modules/services/search/manticore.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/manticore.nix)

## `services.manticore.settings`

Configuration for Manticoresearch. See <https://manual.manticoresearch.com/Server%20settings> for more information.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{
  searchd = {
    data_dir = "/var/lib/manticore";
    listen = [
      "127.0.0.1:9312"
      "127.0.0.1:9306:mysql"
      "127.0.0.1:9308:http"
    ];
    log = "/var/log/manticore/searchd.log";
    pid_file = "/run/manticore/searchd.pid";
    query_log = "/var/log/manticore/query.log";
  };
}
```

**Example:**

```nix
{
  searchd = {
      listen = [
        "127.0.0.1:9312"
        "127.0.0.1:9306:mysql"
        "127.0.0.1:9308:http"
      ];
      log = "/var/log/manticore/searchd.log";
      query_log = "/var/log/manticore/query.log";
      pid_file = "/run/manticore/searchd.pid";
      data_dir = "/var/lib/manticore";
  };
}
```

**Declared in:** [nixos/modules/services/search/manticore.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/manticore.nix)
