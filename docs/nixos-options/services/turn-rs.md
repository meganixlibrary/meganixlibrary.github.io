---
title: "services.turn-rs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.turn-rs"
license: "MIT"
options: 4
---

# services.turn-rs

## `services.turn-rs.enable`

Whether to enable turn-rs server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/turn-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/turn-rs.nix)

## `services.turn-rs.package`

The turn-rs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.turn-rs
```

**Declared in:** [nixos/modules/services/misc/turn-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/turn-rs.nix)

## `services.turn-rs.secretFile`

Environment variables from this file will be interpolated into the final config file using envsubst with this syntax: `$ENVIRONMENT` or `${VARIABLE}`. The file should contain lines formatted as `SECRET_VAR=SECRET_VALUE`. This is useful to avoid putting secrets into the nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/turn-rs.env"
```

**Declared in:** [nixos/modules/services/misc/turn-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/turn-rs.nix)

## `services.turn-rs.settings`

Turn-rs server config file

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  auth = {
    static_credentials = {
      user1 = "test";
      user2 = "test";
    };
  };
  turn = {
    interfaces = [
      {
        bind = "127.0.0.1:3478";
        external = "127.0.0.1:3478";
        transport = "udp";
      }
      {
        bind = "127.0.0.1:3478";
        external = "127.0.0.1:3478";
        transport = "tcp";
      }
    ];
    realm = "localhost";
  };
}
```

**Declared in:** [nixos/modules/services/misc/turn-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/turn-rs.nix)
