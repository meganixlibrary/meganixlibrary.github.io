---
title: "services.bluesky-pds"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bluesky-pds"
license: "MIT"
options: 20
---

# services.bluesky-pds

## `services.bluesky-pds.enable`

Whether to enable pds.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.package`

The bluesky-pds package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bluesky-pds
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.environmentFiles`

File to load environment variables from. Loaded variables override values set in `environment`.

Use it to set values of `PDS_JWT_SECRET`, `PDS_ADMIN_PASSWORD`, and `PDS_PLC_ROTATION_KEY_K256_PRIVATE_KEY_HEX` secrets. `PDS_JWT_SECRET` and `PDS_ADMIN_PASSWORD` can be generated with

```
openssl rand --hex 16
```

`PDS_PLC_ROTATION_KEY_K256_PRIVATE_KEY_HEX` can be generated with

```
openssl ecparam --name secp256k1 --genkey --noout --outform DER | tail --bytes=+8 | head --bytes=32 | xxd --plain --cols 32
```

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.goat.enable`

Add goat to PATH

**Type:** `boolean`

**Default:**

```nix
config.services.bluesky-pds.enable
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.pdsadmin.enable`

Add pdsadmin script to PATH

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings`

Environment variables to set for the service. Secrets should be specified using `environmentFile`.

Refer to <https://github.com/bluesky-social/atproto/blob/main/packages/pds/src/config/env.ts> for available environment variables.

**Type:** `open submodule of attribute set of (null or string or 16 bit unsigned integer; between 0 and 65535 (both inclusive))`

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.LOG_ENABLED`

Enable logging

**Type:** `null or string`

**Default:**

```nix
"true"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_BLOBSTORE_DISK_LOCATION`

Store blobs at this location, set to null to use e.g. S3

**Type:** `null or string`

**Default:**

```nix
"/var/lib/pds/blocks"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_BLOB_UPLOAD_LIMIT`

Size limit of uploaded blobs in bytes

**Type:** `string`

**Default:**

```nix
"314572800"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_BSKY_APP_VIEW_DID`

DID of bsky frontend

**Type:** `string`

**Default:**

```nix
"did:web:api.bsky.app"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_BSKY_APP_VIEW_URL`

URL of bsky frontend

**Type:** `string`

**Default:**

```nix
"https://api.bsky.app"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_CRAWLERS`

URL of crawlers

**Type:** `string`

**Default:**

```nix
"https://bsky.network"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_DATA_DIRECTORY`

Directory to store state

**Type:** `string`

**Default:**

```nix
"/var/lib/pds"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_DID_PLC_URL`

URL of DID PLC directory

**Type:** `string`

**Default:**

```nix
"https://plc.directory"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_HOSTNAME`

Instance hostname (base domain name)

**Type:** `string`

**Example:**

```nix
"pds.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_INVITE_REQUIRED`

Require invite code for registration

**Type:** `null or string`

**Default:**

```nix
"true"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_PORT`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_RATE_LIMITS_ENABLED`

Enable rate limiting

**Type:** `null or string`

**Default:**

```nix
"true"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_REPORT_SERVICE_DID`

DID of mod service

**Type:** `string`

**Default:**

```nix
"did:plc:ar7c4by46qjdydhdevvrndac"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)

## `services.bluesky-pds.settings.PDS_REPORT_SERVICE_URL`

URL of mod service

**Type:** `string`

**Default:**

```nix
"https://mod.bsky.app"
```

**Declared in:** [nixos/modules/services/web-apps/bluesky-pds.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluesky-pds.nix)
