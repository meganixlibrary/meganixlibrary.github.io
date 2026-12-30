---
title: "services.papra"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.papra"
license: "MIT"
options: 12
---

# services.papra

## `services.papra.enable`

Whether to enable Papra.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.package`

The papra package to use.

**Type:** `package`

**Default:**

```nix
pkgs.papra
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.environment`

Environment variables to pass to Papra. See <https://docs.papra.app/self-hosting/configuration/#configuration-variables> for more information.

**Type:** `open submodule of attribute set of (string or signed integer or floating point number or boolean or absolute path or package)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.environment.DATABASE_URL`

The URL of the database. See <https://docs.papra.app/self-hosting/configuration/#database_url> for more information.

> **Note:** When specifying a `file:` URL with an absolute path through this option, the database's parent directory is automatically added to the systemd service's `ReadWritePaths`. Other local database paths, including paths specified through `environmentFiles`, may need to be added to `ReadWritePaths` manually.

**Type:** `string`

**Default:**

```nix
"file:/var/lib/papra/db.sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.environment.DOCUMENT_STORAGE_FILESYSTEM_ROOT`

The root directory to store documents in. The parent directory must already exist if using a custom path. See <https://docs.papra.app/self-hosting/configuration/#document_storage_filesystem_root> for more information.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/papra/local-documents"
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.environment.INGESTION_FOLDER_ROOT_PATH`

The root directory in which ingestion folders for each organization are stored. The parent directory must already exist if using a custom path. See <https://docs.papra.app/self-hosting/configuration/#ingestion_folder_root_path> for more information.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/papra/ingestion"
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.environment.PORT`

The port on which Papra listens. See <https://docs.papra.app/self-hosting/configuration/#port> for more information.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1221
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.environment.SERVER_SERVE_PUBLIC_DIR`

Whether to serve the public directory. See <https://docs.papra.app/self-hosting/configuration/#server_serve_public_dir> for more information.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.environmentFiles`

Files to load environment variables from in addition to [`services.papra.environment`](#servicespapraenvironment). This is useful to avoid putting secrets into the nix store. See <https://docs.papra.app/self-hosting/configuration/#configuration-variables> for more information.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/papra.env"
]
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.group`

If the default user "papra" is configured then this is the primary group of that user.

**Type:** `string`

**Default:**

```nix
"papra"
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.openFirewall`

Whether to open the firewall for Papra.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)

## `services.papra.user`

User under which Papra runs.

**Type:** `string`

**Default:**

```nix
"papra"
```

**Declared in:** [nixos/modules/services/web-apps/papra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/papra.nix)
