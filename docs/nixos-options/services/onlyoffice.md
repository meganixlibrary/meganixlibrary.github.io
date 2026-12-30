---
title: "services.onlyoffice"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.onlyoffice"
license: "MIT"
options: 17
---

# services.onlyoffice

## `services.onlyoffice.enable`

Whether to enable OnlyOffice DocumentServer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.enableExampleServer`

Whether to enable OnlyOffice example server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.package`

The onlyoffice-documentserver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.onlyoffice-documentserver
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.allowLocalConnections`

Whether to allow the document server to download files from private IP addresses.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.examplePort`

Port the OnlyOffice example server should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.hostname`

FQDN for the OnlyOffice instance.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.jwtSecretFile`

Path to a file that contains the secret to sign web requests using JSON Web Tokens. If left at the default value null signing is disabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.loglevel`

Default loglevel to use for documentserver and converter

**Type:** `string`

**Default:**

```nix
"WARN"
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.port`

Port the OnlyOffice document server should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.postgresHost`

The Postgresql hostname or socket path OnlyOffice should connect to.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.postgresName`

The name of database OnlyOffice should use.

**Type:** `string`

**Default:**

```nix
"onlyoffice"
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.postgresPasswordFile`

Path to a file that contains the password OnlyOffice should use to connect to Postgresql. Unused when using socket authentication.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.postgresUser`

The username OnlyOffice should use to connect to Postgresql. Unused when using socket authentication.

**Type:** `string`

**Default:**

```nix
"onlyoffice"
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.rabbitmqUrl`

The Rabbitmq in amqp URI style OnlyOffice should connect to.

**Type:** `string`

**Default:**

```nix
"amqp://guest:guest@localhost:5672"
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.securityNonceFile`

File holding nginx configuration that sets the nonce used to create secret links.

Example:

```
set $secure_link_secret "changeme";
```

This file must be readable both by nginx and by the onlyoffice documentserver. Since nginx is added to the onlyoffice group, you may want to make the file readable to the onlyoffice group.

NOTE: The file must be a valid nginx configuration file. The secret must not contain `$` characters, as they will be interpreted as variables by nginx.

**Type:** `string`

**Example:**

```nix
"/run/keys/onlyoffice-nginx-nonce.conf"
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.wopi`

Whether to enable Enable WOPI support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)

## `services.onlyoffice.x2t`

The onlyoffice-documentserver.passthru.x2t package to use.

**Type:** `package`

**Default:**

```nix
pkgs."onlyoffice-documentserver.passthru.x2t"
```

**Declared in:** [nixos/modules/services/web-apps/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/onlyoffice.nix)
