---
title: "services.dendrite"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dendrite"
license: "MIT"
options: 28
---

# services.dendrite

## `services.dendrite.enable`

Whether to enable matrix.org dendrite.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.package`

The dendrite package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dendrite
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html). Secrets may be passed to the service without adding them to the world-readable Nix store, by specifying placeholder variables as the option value in Nix and setting these variables accordingly in the environment file. Currently only used for the registration secret to allow secure registration when client_api.registration_disabled is true.

```
  # snippet of dendrite-related config
  services.dendrite.settings.client_api.registration_shared_secret = "$REGISTRATION_SHARED_SECRET";
```

```
  # content of the environment file
  REGISTRATION_SHARED_SECRET=verysecretpassword
```

Note that this file needs to be available on the host on which `dendrite` is running.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/dendrite/registration_secret"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.httpPort`

The port to listen for HTTP requests on.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8008
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.httpsPort`

The port to listen for HTTPS requests on.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.loadCredential`

This can be used to pass secrets to the systemd service without adding them to the nix store. To use the example setting, see the example of [`services.dendrite.settings.global.private_key`](#servicesdendritesettingsglobalprivate_key). See the LoadCredential section of systemd.exec manual for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "private_key:/path/to/my_private_key"
]
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.openRegistration`

Allow open registration without secondary verification (reCAPTCHA).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings`

Configuration for dendrite, see: <https://github.com/matrix-org/dendrite/blob/main/dendrite-sample.yaml> for available options with which to populate settings.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.app_service_api.database.connection_string`

Database for the Appservice API.

**Type:** `string`

**Default:**

```nix
"file:federationapi.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.client_api.registration_disabled`

Whether to disable user registration to the server without the shared secret.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.federation_api.database.connection_string`

Database for the Federation API.

**Type:** `string`

**Default:**

```nix
"file:federationapi.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.global.private_key`

The path to the signing private key file, used to sign requests and events.

```
  nix-shell -p dendrite --command "generate-keys --private-key matrix_key.pem"
```

**Type:** `absolute path or string matching the pattern ^\$CREDENTIALS_DIRECTORY/.+`

**Example:**

```nix
"$CREDENTIALS_DIRECTORY/private_key"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.global.server_name`

The domain name of the server, with optional explicit port. This is used by remote servers to connect to this server. This is also the last part of your UserID.

**Type:** `string`

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.global.trusted_third_party_id_servers`

Lists of domains that the server will trust as identity servers to verify third party identifiers such as phone numbers and email addresses

**Type:** `list of string`

**Default:**

```nix
[
  "matrix.org"
  "vector.im"
]
```

**Example:**

```nix
[
  "matrix.org"
]
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.key_server.database.connection_string`

Database for the Key Server (for end-to-end encryption).

**Type:** `string`

**Default:**

```nix
"file:keyserver.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.media_api.base_path`

Storage path for uploaded media.

**Type:** `string`

**Default:**

```nix
"/var/lib/dendrite/media_store"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.media_api.database.connection_string`

Database for the Media API.

**Type:** `string`

**Default:**

```nix
"file:mediaapi.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.mscs.database.connection_string`

Database for exerimental MSC's.

**Type:** `string`

**Default:**

```nix
"file:mscs.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.relay_api.database.connection_string`

Database for the Relay Server.

**Type:** `string`

**Default:**

```nix
"file:relayapi.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.room_server.database.connection_string`

Database for the Room Server.

**Type:** `string`

**Default:**

```nix
"file:roomserver.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.sync_api.database.connection_string`

Database for the Sync API.

**Type:** `string`

**Default:**

```nix
"file:syncserver.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.sync_api.search.enabled`

Whether to enable Dendrite's full-text search engine.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.sync_api.search.index_path`

The path the search index will be created in.

**Type:** `string`

**Default:**

```nix
"/var/lib/dendrite/searchindex"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.sync_api.search.language`

The language most likely to be used on the server - used when indexing, to ensure the returned results match expectations. A full list of possible languages can be found at <https://github.com/blevesearch/bleve/tree/master/analysis/lang>

**Type:** `string`

**Default:**

```nix
"en"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.user_api.account_database.connection_string`

Database for the User API, accounts.

**Type:** `string`

**Default:**

```nix
"file:userapi_accounts.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.settings.user_api.device_database.connection_string`

Database for the User API, devices.

**Type:** `string`

**Default:**

```nix
"file:userapi_devices.db"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.tlsCert`

The path to the TLS certificate.

```
  nix-shell -p dendrite --command "generate-keys --tls-cert server.crt --tls-key server.key"
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/dendrite/server.cert"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)

## `services.dendrite.tlsKey`

The path to the TLS key.

```
  nix-shell -p dendrite --command "generate-keys --tls-cert server.crt --tls-key server.key"
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/dendrite/server.key"
```

**Declared in:** [nixos/modules/services/matrix/dendrite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/dendrite.nix)
