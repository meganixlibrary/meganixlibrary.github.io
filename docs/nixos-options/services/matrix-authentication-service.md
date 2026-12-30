---
title: "services.matrix-authentication-service"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.matrix-authentication-service"
license: "MIT"
options: 32
---

# services.matrix-authentication-service

## `services.matrix-authentication-service.enable`

Whether to enable Matrix Authentication Service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.package`

The matrix-authentication-service package to use.

**Type:** `package`

**Default:**

```nix
pkgs.matrix-authentication-service
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.createDatabase`

Whether to enable and configure `services.postgresql` to ensure that the database user `matrix-authentication-service` and the database `matrix-authentication-service` exist.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.credentials`

Mapping of credential name to source file-path. Exposed to the unit via LoadCredential and readable inside the service at `${CREDENTIALS_DIRECTORY}/<name>`.

For example:

```
services.matrix-authentication-service.credentials."synapse-secret" = "/run/agenix/synapse-shared";
services.matrix-authentication-service.settings.matrix.secret_file =
  "\${CREDENTIALS_DIRECTORY}/synapse-secret";
```

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.extraConfigFiles`

Extra config files to include.

The configuration files will be included based on the command line argument --config. This allows to configure secrets without having to go through the Nix store, e.g. based on deployment keys if NixOps is in use.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.serviceDependencies`

List of Systemd services to require and wait for when starting the application service, such as the Matrix homeserver if it's running on the same host.

**Type:** `list of string`

**Default:**

```nix
lib.optional config.services.matrix-synapse.enable config.services.matrix-synapse.serviceUnit
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings`

The primary mas configuration. See the [configuration reference](https://element-hq.github.io/matrix-authentication-service/usage/configuration.html) for possible values.

Secrets should be passed in by using the `extraConfigFiles` option.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.database.connect_timeout`

Connection timeout for the connection pool.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.database.idle_timeout`

Idle timeout for the connection pool.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
600
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.database.max_connections`

Maximum number of connections for the connection pool.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.database.max_lifetime`

Maximum lifetime for the connection pool.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
1800
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.database.min_connections`

Minimum number of connections for the connection pool.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.database.uri`

The postgres connection string. Refer to <https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING>. If you need to put secrets in the uri, please use the `extraConfigFiles` option.

**Type:** `string`

**Default:**

```nix
"postgresql:///matrix-authentication-service?host=/run/postgresql"
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.listeners`

Each listener can serve multiple resources, and listen on multiple TCP ports or UNIX sockets.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[
  {
    binds = [
      {
        host = "0.0.0.0";
        port = 8080;
      }
    ];
    name = "web";
    proxy_protocol = false;
    resources = [
      {
        name = "discovery";
      }
      {
        name = "human";
      }
      {
        name = "oauth";
      }
      {
        name = "compat";
      }
      {
        name = "graphql";
      }
      {
        name = "assets";
      }
    ];
  }
  {
    binds = [
      {
        host = "0.0.0.0";
        port = 8081;
      }
    ];
    name = "internal";
    proxy_protocol = false;
    resources = [
      {
        name = "health";
      }
    ];
  }
]
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.listeners.*.binds`

List of addresses and ports to listen to.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.listeners.*.binds.*.host`

Listen on the given host.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.listeners.*.binds.*.port`

Listen on the given port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.listeners.*.name`

The name of the listener, used in logs and metrics.

**Type:** `string`

**Example:**

```nix
"web"
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.listeners.*.proxy_protocol`

Whether to enable the PROXY protocol on the listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.listeners.*.resources`

List of resources to serve.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.listeners.*.resources.*.name`

Serve the given resource.

**Type:** `string`

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.public_base`

Public URL base used when building absolute public URLs.

**Type:** `string`

**Default:**

```nix
"http://[::]:8080/"
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.http.trusted_proxies`

MAS can infer the client IP address from the X-Forwarded-For header. It will trust the value for this header only if the request comes from a trusted reverse proxy listed here.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1/8"
  "::1/128"
]
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.matrix.endpoint`

The URL to which the homeserver is accessible from the service.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.matrix.homeserver`

Corresponds to the server_name in the Synapse configuration file.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.passwords.enabled`

Whether to enable the password database. If disabled, users will only be able to log in using upstream OIDC providers.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.passwords.minimum_complexity`

Minimum complexity required for passwords, estimated by the zxcvbn algorithm. Must be between 0 and 4, default is 3. See <https://github.com/dropbox/zxcvbn#usage> for more information.

**Type:** `one of 0, 1, 2, 3, 4`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.passwords.schemes`

List of password hashing schemes being used. Only change this if you know what you're doing.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[
  {
    algorithm = "argon2id";
    version = 1;
  }
]
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.passwords.schemes.*.algorithm`

Password scheme algorithm.

**Type:** `string`

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.passwords.schemes.*.version`

Password scheme version.

**Type:** `unsigned integer, meaning >=0`

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.upstream_oauth2.providers`

Configuration of upstream providers

**Type:** `null or (list of (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)

## `services.matrix-authentication-service.settings.upstream_oauth2.providers.*.id`

Unique id for the provider, must be a ULID, and can be generated using online tools like <https://www.ulidtools.com>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"01H8PKNWKKRPCBW4YGH1RWV279"
```

**Declared in:** [nixos/modules/services/matrix/matrix-authentication-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-authentication-service.nix)
