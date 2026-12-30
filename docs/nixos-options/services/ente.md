---
title: "services.ente"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ente"
license: "MIT"
options: 23
---

# services.ente

## `services.ente.api.enable`

Whether to enable Museum (API server for ente.io).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.enableLocalDB`

Whether to enable the automatic creation of a local postgres database for museum..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.package`

The museum package to use.

**Type:** `package`

**Default:**

```nix
pkgs.museum
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.domain`

The domain under which the api will be served.

**Type:** `string`

**Example:**

```nix
"api.ente.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.group`

Group under which museum runs. If you set this option you must make sure the group exists.

**Type:** `string`

**Default:**

```nix
"ente"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.nginx.enable`

Whether to enable nginx proxy for the API server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings`

Museum yaml configuration. Refer to upstream [local.yaml](https://github.com/ente-io/ente/blob/main/server/configurations/local.yaml) for more information. You can specify secret values in this configuration by setting `somevalue._secret = "/path/to/file"` instead of setting `somevalue` directly.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings.apps.accounts`

Set this to the URL where your accounts page is running. This is primarily for passkey support.

**Type:** `string`

**Default:**

```nix
"https://accounts.ente.io"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings.apps.cast`

Set this to the URL where your cast page is running. This is for browser and chromecast casting support.

**Type:** `string`

**Default:**

```nix
"https://cast.ente.io"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings.apps.public-albums`

If you're running a self hosted instance and wish to serve public links, set this to the URL where your albums web app is running.

**Type:** `string`

**Default:**

```nix
"https://albums.ente.io"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings.db.host`

The database host

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings.db.name`

The database name

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings.db.port`

The database port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings.db.user`

The database user

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.settings.http.port`

The HTTP port for the museum API service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.api.user`

User under which museum runs. If you set this option you must make sure the user exists.

**Type:** `string`

**Default:**

```nix
"ente"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.web.enable`

Whether to enable Ente web frontend (Photos, Albums).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.web.package`

The ente-web package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ente-web
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.web.domains.accounts`

The domain under which the accounts frontend will be served.

**Type:** `string`

**Example:**

```nix
"accounts.ente.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.web.domains.albums`

The domain under which the albums frontend will be served.

**Type:** `string`

**Example:**

```nix
"albums.ente.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.web.domains.api`

The domain under which the api is served. This will NOT serve the api itself, but is a required setting to host the frontends! This will automatically be set for you if you enable both the api server and web frontends.

**Type:** `string`

**Example:**

```nix
"api.ente.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.web.domains.cast`

The domain under which the cast frontend will be served.

**Type:** `string`

**Example:**

```nix
"cast.ente.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)

## `services.ente.web.domains.photos`

The domain under which the photos frontend will be served.

**Type:** `string`

**Example:**

```nix
"photos.ente.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/ente.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ente.nix)
