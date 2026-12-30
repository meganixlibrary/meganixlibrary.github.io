---
title: "services.rstudio-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rstudio-server"
license: "MIT"
options: 6
---

# services.rstudio-server

## `services.rstudio-server.enable`

Whether to enable RStudio server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/rstudio-server/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/rstudio-server/default.nix)

## `services.rstudio-server.package`

The rstudio-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rstudio-server
```

**Example:**

```nix
rstudioServerWrapper.override { packages = [ pkgs.rPackages.ggplot2 ]; }
```

**Declared in:** [nixos/modules/services/development/rstudio-server/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/rstudio-server/default.nix)

## `services.rstudio-server.listenAddr`

Address to listen on (www-address in rserver.conf).

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/development/rstudio-server/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/rstudio-server/default.nix)

## `services.rstudio-server.rserverExtraConfig`

Extra contents for rserver.conf.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/development/rstudio-server/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/rstudio-server/default.nix)

## `services.rstudio-server.rsessionExtraConfig`

Extra contents for resssion.conf.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/development/rstudio-server/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/rstudio-server/default.nix)

## `services.rstudio-server.serverWorkingDir`

Default working directory for server (server-working-dir in rserver.conf).

**Type:** `string`

**Default:**

```nix
"/var/lib/rstudio-server"
```

**Declared in:** [nixos/modules/services/development/rstudio-server/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/rstudio-server/default.nix)
