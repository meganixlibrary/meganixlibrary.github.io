---
title: "services.scion"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.scion"
license: "MIT"
options: 15
---

# services.scion

## `services.scion.enable`

Whether to enable all of the scion components and services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/scion/scion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion.nix)

## `services.scion.package`

The scion package to use.

**Type:** `package`

**Default:**

```nix
pkgs.scion
```

**Declared in:** [nixos/modules/services/networking/scion/scion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion.nix)

## `services.scion.bypassBootstrapWarning`

bypass Nix warning about SCION PKI bootstrapping

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/scion/scion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion.nix)

## `services.scion.scion-control.enable`

Whether to enable the scion-control service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/scion/scion-control.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-control.nix)

## `services.scion.scion-control.settings`

scion-control configuration. Refer to <https://docs.scion.org/en/latest/manuals/common.html> for details on supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  path_db = {
    connection = "/run/scion-control/control.path.db";
  };
  log.console = {
    level = "info";
  };
}
```

**Declared in:** [nixos/modules/services/networking/scion/scion-control.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-control.nix)

## `services.scion.scion-daemon.enable`

Whether to enable the scion-daemon service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/scion/scion-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-daemon.nix)

## `services.scion.scion-daemon.settings`

scion-daemon configuration. Refer to <https://docs.scion.org/en/latest/manuals/common.html> for details on supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  path_db = {
    connection = "/run/scion-daemon/sd.path.db";
  };
  log.console = {
    level = "info";
  };
}
```

**Declared in:** [nixos/modules/services/networking/scion/scion-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-daemon.nix)

## `services.scion.scion-dispatcher.enable`

Whether to enable the scion-dispatcher service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/scion/scion-dispatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-dispatcher.nix)

## `services.scion.scion-dispatcher.settings`

scion-dispatcher configuration. Refer to <https://docs.scion.org/en/latest/manuals/common.html> for details on supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dispatcher = {
    id = "dispatcher";
    socket_file_mode = "0770";
    application_socket = "/dev/shm/dispatcher/default.sock";
  };
  log.console = {
    level = "info";
  };
}
```

**Declared in:** [nixos/modules/services/networking/scion/scion-dispatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-dispatcher.nix)

## `services.scion.scion-ip-gateway.enable`

Whether to enable the scion-ip-gateway service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/scion/scion-ip-gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-ip-gateway.nix)

## `services.scion.scion-ip-gateway.config`

scion-ip-gateway daemon configuration

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  tunnel = {
    src_ipv4 = "172.16.100.1";
  };
}
```

**Declared in:** [nixos/modules/services/networking/scion/scion-ip-gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-ip-gateway.nix)

## `services.scion.scion-ip-gateway.trafficConfig`

scion-ip-gateway traffic configuration

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ASes = {
    "2-ffaa:0:b" = {
      Nets = [
          "172.16.1.0/24"
      ];
    };
  };
  ConfigVersion = 9001;
}
```

**Declared in:** [nixos/modules/services/networking/scion/scion-ip-gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-ip-gateway.nix)

## `services.scion.scion-router.enable`

Whether to enable the scion-router service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/scion/scion-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-router.nix)

## `services.scion.scion-router.settings`

scion-router configuration. Refer to <https://docs.scion.org/en/latest/manuals/common.html> for details on supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general.id = "br";
}
```

**Declared in:** [nixos/modules/services/networking/scion/scion-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion-router.nix)

## `services.scion.stateless`

Setting this value to false (stateful) can lead to improved caching and performance.

This option decides whether to persist the SCION path sqlite databases on disk or not. Persisting this data can lead to database corruption in extreme cases such as power outage, meaning SCION fails to work on the next boot. This is being investigated.

If true, /run/scion-\* is used for data If false, use /var/lib/scion-\* is used for data

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/scion/scion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/scion/scion.nix)
