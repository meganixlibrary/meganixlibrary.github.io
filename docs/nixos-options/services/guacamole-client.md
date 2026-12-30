---
title: "services.guacamole-client"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.guacamole-client"
license: "MIT"
options: 6
---

# services.guacamole-client

## `services.guacamole-client.enable`

Whether to enable Apache Guacamole Client (Tomcat).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-client.nix)

## `services.guacamole-client.enableWebserver`

Enable the Guacamole web application in a Tomcat webserver.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-client.nix)

## `services.guacamole-client.package`

The guacamole-client package to use.

**Type:** `package`

**Default:**

```nix
pkgs.guacamole-client
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-client.nix)

## `services.guacamole-client.logbackXml`

Configuration file that correspond to `logback.xml`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/logback.xml"
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-client.nix)

## `services.guacamole-client.settings`

Configuration written to `guacamole.properties`.

> **Note:** The Guacamole web application uses one main configuration file called `guacamole.properties`. This file is the common location for all configuration properties read by Guacamole or any extension of Guacamole, including authentication providers.

**Type:** `open submodule of attribute set of (string, package, bool, int or float)`

**Default:**

```nix
{
  guacd-hostname = "localhost";
  guacd-port = 4822;
}
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-client.nix)

## `services.guacamole-client.userMappingXml`

Configuration file that correspond to `user-mapping.xml`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/user-mapping.xml"
```

**Declared in:** [nixos/modules/services/web-apps/guacamole-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/guacamole-client.nix)
