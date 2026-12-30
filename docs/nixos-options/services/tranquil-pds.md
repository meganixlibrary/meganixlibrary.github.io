---
title: "services.tranquil-pds"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tranquil-pds"
license: "MIT"
options: 16
---

# services.tranquil-pds

## `services.tranquil-pds.enable`

Whether to enable tranquil-pds AT Protocol personal data server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.package`

The tranquil-pds package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tranquil-pds
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.dataDir`

Working directory for tranquil-pds. Also expected to be used for data (blobs)

**Type:** `string`

**Default:**

```nix
"/var/lib/tranquil-pds"
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.database.createLocally`

Create the postgres database and user on the local host.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.environmentFiles`

File to load environment variables from. Loaded variables override values set in `environment`.

Use it to set values of `JWT_SECRET`, `DPOP_SECRET` and `MASTER_KEY`.

Generate these with:

```
openssl rand -base64 48
```

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.group`

Group under which tranquil-pds runs

**Type:** `string`

**Default:**

```nix
"tranquil-pds"
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings`

Configuration options to set for the service. Secrets should be specified using `environmentFile`.

Refer to <https://tangled.org/tranquil.farm/tranquil-pds/blob/main/example.toml> for available configuration options.

**Type:** `open submodule of (TOML value)`

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings.frontend.enabled`

Whether to enable serving the frontend from the backend. Disable to serve the frontend manually.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings.frontend.dir`

The tranquil-pds-frontend package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tranquil-pds-frontend
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings.server.host`

Host for tranquil-pds to listen on

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings.server.hostname`

The public-facing hostname of the PDS

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"pds.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings.server.max_blob_size`

Maximum allowed blob size in bytes.

**Type:** `signed integer`

**Default:**

```nix
10737418240
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings.server.port`

Port for tranquil-pds to listen on

**Type:** `signed integer`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings.storage.path`

Directory for storing blobs

**Type:** `absolute path`

**Default:**

```nix
"\${cfg.dataDir}/blobs"
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.settings.tranquil_store.data_dir`

Directory for tranquil-store files

**Type:** `absolute path`

**Default:**

```nix
"\${cfg.dataDir}/store"
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)

## `services.tranquil-pds.user`

User under which tranquil-pds runs

**Type:** `string`

**Default:**

```nix
"tranquil-pds"
```

**Declared in:** [nixos/modules/services/web-apps/tranquil-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/tranquil-pds.nix)
