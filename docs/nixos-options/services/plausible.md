---
title: "services.plausible"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.plausible"
license: "MIT"
options: 22
---

# services.plausible

## `services.plausible.enable`

Whether to enable plausible.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.package`

The plausible package to use.

**Type:** `package`

**Default:**

```nix
pkgs.plausible
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.adminUser.email`

Email address of an admin user to seed into the database before the Plausible web server starts accepting connections.

Plausible Community Edition shows an unauthenticated "first launch" setup wizard whenever no user exists in the database, which redirects every page to `/register` and lets anyone reaching the instance over the network create the first admin account. Setting this option (and [`services.plausible.adminUser.passwordHashFile`](#servicesplausibleadminuserpasswordhashfile)) seeds an admin user before the port is opened, so the wizard is never reachable by strangers.

When `null`, no user is seeded and Plausible's setup wizard is used as usual.

Seeding is idempotent: if any user already exists, no user is created.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"admin@example.org"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.adminUser.name`

Display name of the seeded admin user (see [`services.plausible.adminUser.email`](#servicesplausibleadminuseremail)).

**Type:** `string`

**Default:**

```nix
"Admin"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.adminUser.passwordHashFile`

Path to a file containing the bcrypt hash of the seeded admin user's password (see [`services.plausible.adminUser.email`](#servicesplausibleadminuseremail)).

Using a hash file (rather than the plaintext password) means the plaintext never has to be stored on disk or in the Nix store. Generate a hash e.g. with `mkpasswd -m bcrypt` (the resulting `$2b$...` string).

This file is read via systemd's `LoadCredential`, so it does not enter the Nix store.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/plausible-admin-password-hash"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.database.clickhouse.setup`

Whether to enable creating a clickhouse instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.database.clickhouse.url`

The URL to be used to connect to `clickhouse`.

**Type:** `string`

**Default:**

```nix
"http://localhost:8123/default"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.database.postgres.dbname`

Name of the database to use.

**Type:** `string`

**Default:**

```nix
"plausible"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.database.postgres.setup`

Whether to enable creating a postgresql instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.database.postgres.socket`

Path to the UNIX domain-socket to communicate with `postgres`.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.mail.email`

The email id to use for as *from* address of all communications from Plausible.

**Type:** `string`

**Default:**

```nix
"hello@plausible.local"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.mail.smtp.enableSSL`

Whether to enable SSL when connecting to the SMTP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.mail.smtp.hostAddr`

The host address of your smtp server.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.mail.smtp.hostPort`

The port of your smtp server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
25
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.mail.smtp.passwordFile`

The path to the file with the password in case SMTP auth is enabled.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.mail.smtp.retries`

Number of retries to make until mailer gives up.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.mail.smtp.user`

The username/email in case SMTP auth is enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.server.baseUrl`

Public URL where plausible is available.

Note that `/path` components are currently ignored: <https://github.com/plausible/analytics/issues/1182>.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.server.disableRegistration`

Whether to prohibit creating an account in plausible's UI or allow on `invite_only`.

**Type:** `one of true, false, "invite_only"`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.server.listenAddress`

The IP address on which the server is listening.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.server.port`

Port where the service should be available.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)

## `services.plausible.server.secretKeybaseFile`

Path to the secret used by the `phoenix`-framework. Instructions how to generate one are documented in the [framework docs](https://hexdocs.pm/phoenix/Mix.Tasks.Phx.Gen.Secret.html#content).

**Type:** `absolute path or string`

**Declared in:** [nixos/modules/services/web-apps/plausible.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/plausible.nix)
