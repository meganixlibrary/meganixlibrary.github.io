---
title: "services.keycloak"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.keycloak"
license: "MIT"
options: 24
---

# services.keycloak

## `services.keycloak.enable`

Whether to enable the Keycloak identity and access management server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.package`

The keycloak package to use.

**Type:** `package`

**Default:**

```nix
pkgs.keycloak
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.caCert`

The SSL / TLS CA certificate that verifies the identity of the database server.

Required when PostgreSQL is used and SSL is turned on.

For MySQL, if left at `null`, the default Java keystore is used, which should suffice if the server certificate is issued by an official CA.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.createLocally`

Whether to create the database and user on the local host. Set this to `false` if you use an external database or provision a local one yourself.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.host`

Hostname of the database to connect to, or the path of a Unix socket to connect through using socket authentication.

For PostgreSQL, a socket path is the directory containing the socket (e.g. `/run/postgresql`). For MySQL and MariaDB, it is the socket file itself (e.g. `/run/mysqld/mysqld.sock`). The `junixsocket` plugins needed for PostgreSQL and MySQL socket connections are added automatically.

Must be a socket path if [`services.keycloak.database.createLocally`](#serviceskeycloakdatabasecreatelocally) is enabled.

**Type:** `string`

**Default:**

`/run/postgresql` for PostgreSQL or `/run/mysqld/mysqld.sock` for\
MySQL/MariaDB if [`services.keycloak.database.createLocally`](#serviceskeycloakdatabasecreatelocally)\
is enabled, otherwise `localhost`

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.name`

Name of the database to connect to. Must be `keycloak` if [`services.keycloak.database.createLocally`](#serviceskeycloakdatabasecreatelocally) is enabled.

**Type:** `string`

**Default:**

```nix
"keycloak"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.passwordFile`

The path to a file containing the database password.

Not required if [`services.keycloak.database.host`](#serviceskeycloakdatabasehost) is a Unix socket path.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/db_password"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.port`

Port of the database to connect to.

For PostgreSQL socket connections, this selects the socket file (`.s.PGSQL.<port>`) within the socket directory. It is unused for MySQL and MariaDB socket connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

[`services.postgresql.settings.port`](postgresql.md#servicespostgresqlsettingsport) for a locally created\
PostgreSQL database, otherwise the default port of the selected database.

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.type`

The type of database Keycloak should connect to.

**Type:** `one of "mysql", "mariadb", "postgresql"`

**Default:**

```nix
"postgresql"
```

**Example:**

```nix
"mariadb"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.useSSL`

Whether the database connection should be secured by SSL / TLS.

Defaults to `false` for localhost and Unix socket connections.

**Type:** `boolean`

**Default:**

```nix
config.services.keycloak.database.host != "localhost" && !lib.hasPrefix "/" config.services.keycloak.database.host
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.database.username`

Username to connect to the database with. Must be `keycloak` if [`services.keycloak.database.createLocally`](#serviceskeycloakdatabasecreatelocally) is enabled.

**Type:** `string`

**Default:**

```nix
"keycloak"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.initialAdminPassword`

Initial password set for the temporary `admin` user. The password is not stored safely and should be changed immediately in the admin panel.

See [Admin bootstrap and recovery](https://www.keycloak.org/server/bootstrap-admin-recovery) for details.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.plugins`

Keycloak plugin jar, ear files or derivations containing them. Packaged plugins are available through `pkgs.keycloak.plugins`.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.realmFiles`

Realm files that the server is going to import during startup. If a realm already exists in the server, the import operation is skipped. Importing the master realm is not supported. All files are expected to be in `json` format. See the [documentation](https://www.keycloak.org/server/importExport) for further information.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  ./some/realm.json
  ./another/realm.json
]
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.settings`

Configuration options corresponding to parameters set in `conf/keycloak.conf`.

Most available options are documented at <https://www.keycloak.org/server/all-config>.

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting `conf/keycloak.conf` file, the `https-key-store-password` key will be set to the contents of the `/run/keys/store_password` file.

**Type:** `open submodule of attribute set of (null or string or signed integer or boolean or attribute set of absolute path)`

**Example:**

```nix
{
  hostname = "keycloak.example.com";
  https-key-store-file = "/path/to/file";
  https-key-store-password = { _secret = "/run/keys/store_password"; };
}
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.settings.hostname`

The hostname part of the public URL used as base for all frontend requests.

See <https://www.keycloak.org/server/hostname> for more information about hostname configuration.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"keycloak.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.settings.hostname-backchannel-dynamic`

Enables dynamic resolving of backchannel URLs, including hostname, scheme, port and context path.

See <https://www.keycloak.org/server/hostname> for more information about hostname configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.settings.http-host`

On which address Keycloak should accept new connections.

**Type:** `string`

**Default:**

```nix
"::"
```

**Example:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.settings.http-port`

On which port Keycloak should listen for new HTTP connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
80
```

**Example:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.settings.http-relative-path`

The path relative to `/` for serving resources.

> **Note:** In versions of Keycloak using Wildfly (\<17), this defaulted to `/auth`. If upgrading from the Wildfly version of Keycloak, i.e. a NixOS version before 22.05, you'll likely want to set this to `/auth` to keep compatibility with your clients.
>
> See <https://www.keycloak.org/migration/migrating-to-quarkus> for more information on migrating from Wildfly to Quarkus.

**Type:** `string`

**Default:**

```nix
"/"
```

**Example:**

```nix
"/auth"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.settings.https-port`

On which port Keycloak should listen for new HTTPS connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Example:**

```nix
8443
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.sslCertificate`

The path to a PEM formatted certificate to use for TLS/SSL connections.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/ssl_cert"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.sslCertificateKey`

The path to a PEM formatted private key to use for TLS/SSL connections.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/ssl_key"
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)

## `services.keycloak.themes`

Additional theme packages for Keycloak. Each theme is linked into subdirectory with a corresponding attribute name.

Theme packages consist of several subdirectories which provide different theme types: for example, `account`, `login` etc. After adding a theme to this option you can select it by its name in Keycloak administration console.

**Type:** `attribute set of package`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/keycloak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/keycloak.nix)
