---
title: "services.plantuml-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.plantuml-server"
license: "MIT"
options: 13
---

# services.plantuml-server

## `services.plantuml-server.enable`

Whether to enable PlantUML server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.package`

The plantuml-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.plantuml-server
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.packages.jdk`

The jdk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.packages.jetty`

The jetty package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jetty_12
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.graphvizPackage`

The graphviz package to use.

**Type:** `package`

**Default:**

```nix
pkgs.graphviz
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.group`

Group which runs PlantUML server.

**Type:** `string`

**Default:**

```nix
"plantuml"
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.home`

Home directory of the PlantUML server instance.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/plantuml"
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.httpAuthorization`

When calling the proxy endpoint, the value of HTTP_AUTHORIZATION will be used to set the HTTP Authorization header.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.listenHost`

Host to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.listenPort`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.plantumlLimitSize`

Limits image width and height.

**Type:** `signed integer`

**Default:**

```nix
4096
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.plantumlStats`

Set it to on to enable statistics report (https://plantuml.com/statistics-report).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)

## `services.plantuml-server.user`

User which runs PlantUML server.

**Type:** `string`

**Default:**

```nix
"plantuml"
```

**Declared in:** [nixos/modules/services/web-apps/plantuml-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plantuml-server.nix)
