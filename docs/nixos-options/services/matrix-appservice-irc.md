---
title: "services.matrix-appservice-irc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.matrix-appservice-irc"
license: "MIT"
options: 20
---

# services.matrix-appservice-irc

## `services.matrix-appservice-irc.enable`

Whether to enable the Matrix/IRC bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.localpart`

The user_id localpart to assign to the appservice

**Type:** `string`

**Default:**

```nix
"appservice-irc"
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.needBindingCap`

Whether the daemon needs to bind to ports below 1024 (e.g. for the ident service)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.passwordEncryptionKeyLength`

Length of the key to encrypt IRC passwords with

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
4096
```

**Example:**

```nix
8192
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.port`

The port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8009
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.registrationUrl`

The URL where the application service is listening for homeserver requests, from the Matrix homeserver perspective.

**Type:** `string`

**Example:**

```nix
"http://localhost:8009"
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings`

Configuration for the appservice, see <https://github.com/matrix-org/matrix-appservice-irc/blob/4.0.1/config.sample.yaml> for supported values

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.database`

Configuration for the database

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.database.connectionString`

The database connection string

**Type:** `string`

**Default:**

```nix
"nedb://var/lib/matrix-appservice-irc/data"
```

**Example:**

```nix
"postgres://username:password@host:port/databasename"
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.database.engine`

Which database engine to use

**Type:** `string`

**Default:**

```nix
"nedb"
```

**Example:**

```nix
"postgres"
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.homeserver`

Homeserver configuration

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.homeserver.domain`

The 'domain' part for user IDs on this home server. Usually (but not always) is the "domain name" part of the homeserver URL.

**Type:** `string`

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.homeserver.url`

The URL to the home server for client-server API calls

**Type:** `string`

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.ircService`

IRC bridge configuration

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.ircService.mediaProxy.bindPort`

Port that the media proxy binds to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
11111
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.ircService.mediaProxy.publicUrl`

URL under which the media proxy is publicly acccessible.

**Type:** `string`

**Example:**

```nix
"https://matrix.example.com/media"
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.ircService.mediaProxy.signingKeyPath`

Path to the signing key file for authenticated media.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/matrix-appservice-irc/media-signingkey.jwk"
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.ircService.mediaProxy.ttlSeconds`

Lifetime in seconds, that generated URLs stay valid.

Set the lifetime to 0 to prevent URLs from becoming invalid.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
3600
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.ircService.passwordEncryptionKeyPath`

Location of the key with which IRC passwords are encrypted for storage. Will be generated on first run if not present.

**Type:** `string`

**Default:**

```nix
"/var/lib/matrix-appservice-irc/passkey.pem"
```

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)

## `services.matrix-appservice-irc.settings.ircService.servers`

IRC servers to connect to

**Type:** `open submodule of (JSON value)`

**Declared in:** [nixos/modules/services/matrix/appservice-irc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/appservice-irc.nix)
