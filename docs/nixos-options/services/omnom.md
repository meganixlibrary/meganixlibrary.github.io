---
title: "services.omnom"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.omnom"
license: "MIT"
options: 26
---

# services.omnom

## `services.omnom.enable`

Whether to enable Omnom, a webpage bookmarking and snapshotting service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.package`

The omnom package to use.

**Type:** `package`

**Default:**

```nix
pkgs.omnom
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.dataDir`

The directory where Omnom stores its data files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/omnom"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.group`

The Omnom service group.

**Type:** `non-empty string`

**Default:**

```nix
"omnom"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.openFirewall`

Whether to open ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.passwordFile`

File containing the password for the SMTP user.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.port`

The Omnom service port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7331
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings`

Configuration options for the /etc/omnom/config.yml file.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.activitypub.privkey`

ActivityPub private key. Will be generated, by default.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.omnom.dataDir}/private.pem"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.activitypub.pubkey`

ActivityPub public key. Will be generated, by default.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.omnom.dataDir}/public.pem"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.app.debug`

Whether to enable debug mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.app.disable_signup`

Whether to enable restricting user creation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.app.results_per_page`

Number of results per page.

**Type:** `signed integer`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.db.connection`

Database connection URI.

**Type:** `string`

**Default:**

```nix
"${config.services.omnom.dataDir}/db.sqlite3"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.db.type`

Database type.

**Type:** `value "sqlite" (singular enum)`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.server.address`

Server address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:${config.services.omnom.port}"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.server.secure_cookie`

Whether to limit cookies to a secure channel.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.smtp.connection_timeout`

Connection timeout duration in seconds.

**Type:** `signed integer`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.smtp.host`

SMTP server hostname.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.smtp.port`

SMTP server port address.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
25
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.smtp.send_timeout`

Send timeout duration in seconds.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.smtp.sender`

Omnom sender e-mail.

**Type:** `string`

**Default:**

```nix
"Omnom <omnom@127.0.0.1>"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.smtp.tls`

Whether to enable Whether TLS encryption should be used..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.smtp.tls_allow_insecure`

Whether to enable Whether to allow insecure TLS..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.settings.storage.type`

Storage type.

**Type:** `string`

**Default:**

```nix
"fs"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)

## `services.omnom.user`

The Omnom service user.

**Type:** `non-empty string`

**Default:**

```nix
"omnom"
```

**Declared in:** [nixos/modules/services/misc/omnom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/omnom.nix)
