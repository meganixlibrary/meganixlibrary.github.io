---
title: "services.guacamole-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.guacamole-server"
license: "MIT"
options: 5
---

# services.guacamole-server

## `services.guacamole-server.enable`

Whether to enable Apache Guacamole Server (guacd).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-server.nix)

## `services.guacamole-server.package`

The guacamole-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.guacamole-server
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-server.nix)

## `services.guacamole-server.extraEnvironment`

Environment variables to pass to guacd.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ENVIRONMENT = "production";
}
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-server.nix)

## `services.guacamole-server.host`

The host name or IP address the server should listen to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-server.nix)

## `services.guacamole-server.port`

The port the guacd server should listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4822
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-server.nix)
