---
title: "services.webdav"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.webdav"
license: "MIT"
options: 7
---

# services.webdav

## `services.webdav.enable`

Whether to enable WebDAV server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav.nix)

## `services.webdav.package`

The webdav package to use.

**Type:** `package`

**Default:**

```nix
pkgs.webdav
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav.nix)

## `services.webdav.configFile`

Path to config file. If this option is set, it will override any configuration done in options.services.webdav.settings.

**Type:** `absolute path`

**Default:**

```nix
"Config file generated from services.webdav.settings"
```

**Example:**

```nix
"/etc/webdav/config.yaml"
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav.nix)

## `services.webdav.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav.nix)

## `services.webdav.group`

Group under which WebDAV runs.

**Type:** `string`

**Default:**

```nix
"webdav"
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav.nix)

## `services.webdav.settings`

Attrset that is converted and passed as config file. Available options can be found at [here](https://github.com/hacdias/webdav).

This program supports reading username and password configuration from environment variables, so it's strongly recommended to store username and password in a separate [EnvironmentFile](https://www.freedesktop.org/software/systemd/man/systemd.exec.html#EnvironmentFile=). This prevents adding secrets to the world-readable Nix store.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
    address = "0.0.0.0";
    port = 8080;
    directory = "/srv/public";
    permissions = "R";
    users = [
      {
        username = "{env}ENV_USERNAME";
        password = "{env}ENV_PASSWORD";
      }
    ];
}
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav.nix)

## `services.webdav.user`

User account under which WebDAV runs.

**Type:** `string`

**Default:**

```nix
"webdav"
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav.nix)
