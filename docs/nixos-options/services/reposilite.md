---
title: "services.reposilite"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.reposilite"
license: "MIT"
options: 37
---

# services.reposilite

## `services.reposilite.enable`

Whether to enable Reposilite.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.package`

The reposilite package to use.

**Type:** `package`

**Default:**

```nix
pkgs.reposilite
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.database`

Database options.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.database.dbname`

Database name.

**Type:** `string`

**Default:**

```nix
"reposilite"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.database.passwordFile`

Path to the file containing the password for the database connection. This file must be readable by [`services.reposilite.user`](#servicesreposiliteuser).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.database.path`

Path to the embedded database file. Set to `--temporary` to use an in-memory database.

**Type:** `string`

**Default:**

```nix
"reposilite.db"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.database.port`

Database TCP port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if type == "postgresql" then 5432 else 3306
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.database.type`

Database engine to use.

**Type:** `one of "h2", "mariadb", "mysql", "postgresql", "sqlite"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"reposilite"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.extraArgs`

Extra arguments/parameters passed to the Reposilite. Can be used for first token generation.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "--token" "name:tempsecrettoken" ]
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.group`

The group to run Reposilite under.

**Type:** `string`

**Default:**

```nix
"reposilite"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.keyPasswordFile`

Path the the file containing the password used to unlock the Java KeyStore file specified in [`services.reposilite.settings.keyPath`](#servicesreposilitesettingskeypath). This file must be readable my [`services.reposilite.user`](#servicesreposiliteuser).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.openFirewall`

Whether to open the firewall ports for Reposilite. If SSL is enabled, its port will be opened too.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.plugins`

List of plugins to add to Reposilite.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"with reposilitePlugins; [ checksum groovy ]"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings`

Configuration written to the reposilite.cdn file

**Type:** `open submodule of (CDN value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.basePath`

Custom base path for this Reposilite instance. It is not recommended changing this, you should instead prioritize using a different subdomain.

**Type:** `string`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.bypassExternalCache`

Add cache bypass headers to responses from /api/\* to avoid issues with proxies such as Cloudflare.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.cachedLogSize`

Amount of messages stored in the cache logger.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
50
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.compressionStrategy`

Compression algorithm used by this instance of Reposilite. `none` reduces usage of CPU & memory, but requires transfering more data.

**Type:** `one of "none", "gzip"`

**Default:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.database`

Database connection string. Please use [`services.reposilite.database`](#servicesreposilitedatabase) instead. See <https://reposilite.com/guide/general#local-configuration> for valid values.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.databaseThreadPool`

Maximum amount of concurrent connections to the database. (one per thread) Embedded databases (sqlite, h2) do not support truly concurrent connections, so the value will always be `1` if they are used.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.debugEnabled`

Whether to enable debug mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.defaultFrontend`

Whether to enable the default included frontend with a dashboard.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.enforceSsl`

Whether to redirect all traffic to SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.hostname`

The hostname to bind to. Set to `0.0.0.0` to accept connections from everywhere, or `127.0.0.1` to restrict to localhost."

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.idleTimeout`

Default idle timeout used by Jetty.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
30000
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.ioThreadPool`

The IO thread pool handles all tasks that may benefit from non-blocking IO. (min: 2) Because most tasks are redirected to IO thread pool, it might be a good idea to keep it at least equal to web thread pool.

**Type:** `integer between 2 and 65535 (both inclusive)`

**Default:**

```nix
8
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.keyPassword`

Plaintext password used to unlock the Java KeyStore set in [`services.reposilite.settings.keyPath`](#servicesreposilitesettingskeypath). WARNING: this option is insecure and should not be used to store the password. Consider using [`services.reposilite.keyPasswordFile`](#servicesreposilitekeypasswordfile) instead.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.keyPath`

Path to the .jsk KeyStore or paths to the PKCS#8 certificate and private key, separated by a space (see example). You can use `${WORKING_DIRECTORY}` to refer to paths relative to Reposilite's working directory. If you are using a Java KeyStore, don't forget to specify the password via the `REPOSILITE_LOCAL_KEYPASSWORD` environment variable. See <https://reposilite.com/guide/ssl> for more information on how to set SSL up.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"\${WORKING_DIRECTORY}/cert.pem \${WORKING_DIRECTORY}/key.pem"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.port`

The TCP port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.sslEnabled`

Whether to listen for encrypted connections on `settings.sslPort`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.sslPort`

SSL port to bind to. SSL needs to be enabled explicitly via `settings.enableSsl`.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.settings.webThreadPool`

Maximum amount of threads used by the core thread pool. (min: 5) The web thread pool handles the first few steps of incoming HTTP connections, tasks are redirected as soon as possible to the IO thread pool.

**Type:** `integer between 5 and 65535 (both inclusive)`

**Default:**

```nix
16
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.useACMEHost`

Host of an existing Let's Encrypt certificate to use for SSL. Make sure that the certificate directory is readable by the `reposilite` user or group, for example via `security.acme.certs.<cert>.group`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts)*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.user`

The user to run Reposilite under.

**Type:** `string`

**Default:**

```nix
"reposilite"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)

## `services.reposilite.workingDirectory`

Working directory for Reposilite.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/reposilite"
```

**Declared in:** [nixos/modules/services/web-apps/reposilite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/reposilite.nix)
