---
title: "services.pgbouncer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pgbouncer"
license: "MIT"
options: 19
---

# services.pgbouncer

## `services.pgbouncer.enable`

Whether to enable PostgreSQL connection pooler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.package`

The pgbouncer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pgbouncer
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.group`

The group pgbouncer is run as.

**Type:** `string`

**Default:**

```nix
"pgbouncer"
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.homeDir`

Specifies the home directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pgbouncer"
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.openFilesLimit`

Maximum number of open files.

**Type:** `signed integer`

**Default:**

```nix
65536
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.openFirewall`

Whether to automatically open the specified TCP port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings`

Configuration for PgBouncer, see <https://www.pgbouncer.org/config.html> for supported values.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.databases`

Detailed information about PostgreSQL database definitions: <https://www.pgbouncer.org/config.html#section-databases>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bardb = "host=localhost dbname=bazdb";
  exampledb = "host=/run/postgresql/ port=5432 auth_user=exampleuser dbname=exampledb sslmode=require";
  foodb = "host=host1.example.com port=5432";
}
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.peers`

Optional.

Detailed information about PostgreSQL database definitions: <https://www.pgbouncer.org/config.html#section-peers>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "1" = "host=host1.example.com";
  "2" = "host=/tmp/pgbouncer-2 port=5555";
}
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.pgbouncer.default_pool_size`

How many server connections to allow per user/database pair. Can be overridden in the per-database configuration.

**Type:** `signed integer`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.pgbouncer.ignore_startup_parameters`

By default, PgBouncer allows only parameters it can keep track of in startup packets: client_encoding, datestyle, timezone and standard_conforming_strings.

All others parameters will raise an error. To allow others parameters, they can be specified here, so that PgBouncer knows that they are handled by the admin and it can ignore them.

If you need to specify multiple values, use a comma-separated list.

IMPORTANT: When using prometheus-pgbouncer-exporter, you need: extra_float_digits <https://github.com/prometheus-community/pgbouncer_exporter#pgbouncer-configuration>

**Type:** `null or strings concatenated with ","`

**Default:**

```nix
null
```

**Example:**

```nix
"extra_float_digits"
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.pgbouncer.listen_addr`

Specifies a list (comma-separated) of addresses where to listen for TCP connections. You may also use \* meaning “listen on all addresses”. When not set, only Unix socket connections are accepted.

Addresses can be specified numerically (IPv4/IPv6) or by name.

**Type:** `null or strings concatenated with ","`

**Default:**

```nix
null
```

**Example:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.pgbouncer.listen_port`

Which port to listen on. Applies to both TCP and Unix sockets.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6432
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.pgbouncer.max_client_conn`

Maximum number of client connections allowed.

When this setting is increased, then the file descriptor limits in the operating system might also have to be increased. Note that the number of file descriptors potentially used is more than maxClientConn. If each user connects under its own user name to the server, the theoretical maximum used is: maxClientConn + (max pool_size \* total databases \* total users)

If a database user is specified in the connection string (all users connect under the same user name), the theoretical maximum is: maxClientConn + (max pool_size \* total databases)

The theoretical maximum should never be reached, unless somebody deliberately crafts a special load for it. Still, it means you should set the number of file descriptors to a safely high number.

**Type:** `signed integer`

**Default:**

```nix
100
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.pgbouncer.max_db_connections`

Do not allow more than this many server connections per database (regardless of user). This considers the PgBouncer database that the client has connected to, not the PostgreSQL database of the outgoing connection.

This can also be set per database in the \[databases\] section.

Note that when you hit the limit, closing a client connection to one pool will not immediately allow a server connection to be established for another pool, because the server connection for the first pool is still open. Once the server connection closes (due to idle timeout), a new server connection will immediately be opened for the waiting pool.

0 = unlimited

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.pgbouncer.max_user_connections`

Do not allow more than this many server connections per user (regardless of database). This considers the PgBouncer user that is associated with a pool, which is either the user specified for the server connection or in absence of that the user the client has connected as.

This can also be set per user in the \[users\] section.

Note that when you hit the limit, closing a client connection to one pool will not immediately allow a server connection to be established for another pool, because the server connection for the first pool is still open. Once the server connection closes (due to idle timeout), a new server connection will immediately be opened for the waiting pool.

0 = unlimited

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.pgbouncer.pool_mode`

Specifies when a server connection can be reused by other clients.

session Server is released back to pool after client disconnects. Default. transaction Server is released back to pool after transaction finishes. statement Server is released back to pool after query finishes. Transactions spanning multiple statements are disallowed in this mode.

**Type:** `one of "session", "transaction", "statement"`

**Default:**

```nix
"session"
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.settings.users`

Optional.

Detailed information about PostgreSQL user definitions: <https://www.pgbouncer.org/config.html#section-users>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user1 = "pool_mode=session";
}
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)

## `services.pgbouncer.user`

The user pgbouncer is run as.

**Type:** `string`

**Default:**

```nix
"pgbouncer"
```

**Declared in:** [nixos/modules/services/databases/pgbouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/pgbouncer.nix)
