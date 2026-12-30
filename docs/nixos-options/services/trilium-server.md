---
title: "services.trilium-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.trilium-server"
license: "MIT"
options: 12
---

# services.trilium-server

## `services.trilium-server.enable`

Whether to enable trilium-server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.package`

The trilium-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.trilium-server
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.dataDir`

The directory storing the notes database and the configuration.

**Type:** `string`

**Default:**

```nix
"/var/lib/trilium"
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.environmentFile`

File to load as the environment file. This allows you to pass secrets in without writing to the nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/secrets/trilium.env"
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.host`

The host address to bind to (defaults to localhost).

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.instanceName`

Instance name used to distinguish between different instances

**Type:** `string`

**Default:**

```nix
"Trilium"
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.nginx`

Configuration for nginx reverse proxy.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.nginx.enable`

Configure the nginx reverse proxy settings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.nginx.hostName`

The hostname use to setup the virtualhost configuration

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.noAuthentication`

If set to true, no password is required to access the web frontend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.noBackup`

Disable periodic database backups.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)

## `services.trilium-server.port`

The port number to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/trilium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/trilium.nix)
