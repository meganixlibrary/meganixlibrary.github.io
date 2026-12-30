---
title: "services.sonic-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sonic-server"
license: "MIT"
options: 3
---

# services.sonic-server

## `services.sonic-server.enable`

Whether to enable Sonic Search Index.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/sonic-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/sonic-server.nix)

## `services.sonic-server.package`

The sonic-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sonic-server
```

**Declared in:** [nixos/modules/services/search/sonic-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/sonic-server.nix)

## `services.sonic-server.settings`

Sonic Server configuration options.

Refer to <https://github.com/valeriansaliou/sonic/blob/master/CONFIGURATION.md> for a full list of available options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{
  store = {
    fst = {
      path = "/var/lib/sonic/fst";
    };
    kv = {
      path = "/var/lib/sonic/kv";
    };
  };
}
```

**Example:**

```nix
{
  channel = {
    inet = "[::1]:1491";
  };
  server = {
    log_level = "debug";
  };
}
```

**Declared in:** [nixos/modules/services/search/sonic-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/sonic-server.nix)
