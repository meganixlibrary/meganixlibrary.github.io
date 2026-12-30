---
title: "services.mediawiki"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mediawiki"
license: "MIT"
options: 59
---

# services.mediawiki

## `services.mediawiki.enable`

Whether to enable MediaWiki.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.package`

The mediawiki package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mediawiki
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.createLocally`

Create the database and database user locally. This currently only applies if database type "mysql" or "postgres" is selected.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.host`

Database host address. Used only if database type is not SQLite.

**Type:** `null or string`

**Default:**

```nix
"\"localhost\""
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"mediawiki"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.passwordFile`

A file containing the password corresponding to `database.user`. Used only if database type is not SQLite.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/mediawiki-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.path`

Path to store the MediaWiki database in if using SQLite.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/lib/mediawiki/data"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.port`

Database host port. Used only if database type is not SQLite.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.socket`

Path to the unix socket file to use for authentication. Used only if database type is not SQLite.

**Type:** `null or absolute path`

**Default:**

```nix
/run/mysqld/mysqld.sock
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.tablePrefix`

If you only have access to a single database and wish to install more than one version of MediaWiki, or have other applications that also use the database, you can give the table names a unique prefix to stop any naming conflicts or confusion. Only used if database type is MySQL. See <https://www.mediawiki.org/wiki/Manual:$wgDBprefix>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.type`

Database engine to use. MySQL/MariaDB is the database of choice by MediaWiki developers.

**Type:** `one of "mysql", "postgres", "mssql", "oracle", "sqlite"`

**Default:**

```nix
"mysql"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.database.user`

Database user. Used only if database type is not SQLite.

**Type:** `null or string`

**Default:**

```nix
"mediawiki"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.extensions`

Attribute set of paths whose content is copied to the `extensions` subdirectory of the MediaWiki installation and enabled in configuration.

Use `null` instead of path to enable extensions that are part of MediaWiki.

**Type:** `attribute set of (null or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Matomo = pkgs.fetchzip {
    url = "https://github.com/DaSchTour/matomo-mediawiki-extension/archive/v4.0.1.tar.gz";
    sha256 = "0g5rd3zp0avwlmqagc59cg9bbkn3r7wx7p6yr80s644mj6dlvs1b";
  };
  ParserFunctions = null;
}
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.extraConfig`

Any additional text to be appended to MediaWiki's LocalSettings.php configuration file. For configuration settings, see <https://www.mediawiki.org/wiki/Manual:Configuration_settings>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  $wgEnableEmail = false;
''
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.finalPackage`

The final package used by the module. This is the package that will have extensions and skins installed.

**Type:** `package` (read only)

**Default:**

```nix
pkg
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost`

Apache configuration can be done by adapting [`services.httpd.virtualHosts`](httpd.md#serviceshttpdvirtualhosts). See [`services.httpd.virtualHosts`](httpd.md#serviceshttpdvirtualhosts) for further information.

**Type:** `submodule`

**Example:**

```nix
{
  hostName = "mediawiki.example.org";
  adminAddr = "webmaster@example.org";
  forceSSL = true;
  enableACME = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.enableUserDir`

Whether to enable serving `~/public_html` as `/~«username»`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.acmeRoot`

Directory for the acme challenge which is PUBLIC, don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.adminAddr`

E-mail address of the server administrator.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"admin@example.org"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.documentRoot`

The path of Apache's document root directory. If left undefined, an empty directory in the Nix store will be used as root.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/data/webserver/docs"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.extraConfig`

These lines go to httpd.conf verbatim. They will go after directories and directory aliases defined by default.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  <Directory /home>
    Options FollowSymlinks
    AllowOverride All
  </Directory>
''
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.forceSSL`

Whether to add a separate nginx server block that permanently redirects (301) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.globalRedirect`

If set, all requests for this host are redirected permanently to the given URL.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://newserver.example.org/"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.hostName`

Canonical hostname for the server.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.http2`

Whether to enable HTTP 2. HTTP/2 is supported in all multi-processing modules that come with httpd. *However, if you use the prefork mpm, there will be severe restrictions.* Refer to <https://httpd.apache.org/docs/2.4/howto/http2.html#mpm-config> for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.listen`

Listen addresses and ports for this virtual host.

> **Note:** This option overrides `addSSL`, `forceSSL` and `onlySSL`.
>
> If you only want to set the addresses manually and not the ports, take a look at `listenAddresses`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    ip = "195.154.1.1";
    port = 443;
    ssl = true;
  }
  {
    ip = "192.154.1.1";
    port = 80;
  }
  {
    ip = "*";
    port = 8080;
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.listen.*.ip`

IP to listen on. 0.0.0.0 for IPv4 only, \* for all.

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.listen.*.port`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.listen.*.ssl`

Whether to enable SSL (https) support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.listenAddresses`

Listen addresses for this virtual host. Compared to `listen` this only sets the addresses and the ports are chosen automatically.

**Type:** `non-empty (list of string)`

**Default:**

```nix
[
  "*"
]
```

**Example:**

```nix
[
  "127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.locations`

Declarative location config. See <https://httpd.apache.org/docs/2.4/mod/core.html#location> for details.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/" = {
    proxyPass = "http://localhost:3000";
  };
  "/foo/bar.png" = {
    alias = "/home/eelco/some-file.png";
  };
};
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.locations.<name>.alias`

Alias directory for requests. See <https://httpd.apache.org/docs/2.4/mod/mod_alias.html#alias>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/your/alias/directory"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.locations.<name>.index`

Adds DirectoryIndex directive. See <https://httpd.apache.org/docs/2.4/mod/mod_dir.html#directoryindex>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"index.php index.html"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.locations.<name>.proxyPass`

Sets up a simple reverse proxy as described by <https://httpd.apache.org/docs/2.4/howto/reverse_proxy.html#simple>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://www.example.org/"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.logFormat`

Log format for Apache's log files. Possible values are: combined, common, referer, agent.

**Type:** `string`

**Default:**

```nix
"common"
```

**Example:**

```nix
"combined"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.robotsEntries`

Specification of pages to be ignored by web crawlers. See <http://www.robotstxt.org/> for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"Disallow: /foo/"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.servedDirs`

This option provides a simple way to serve static directories.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    dir = "/home/eelco/Dev/nix-homepage";
    urlPath = "/nix";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.servedFiles`

This option provides a simple way to serve individual, static files.

> **Note:** This option has been deprecated and will be removed in a future version of NixOS. You can achieve the same result by making use of the `locations.<name>.alias` option.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    file = "/home/eelco/some-file.png";
    urlPath = "/foo/bar.png";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.serverAliases`

Additional names of virtual hosts served by this virtual host configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "www.example.org"
  "www.example.org:8080"
  "example.org"
]
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.sslServerCert`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.sslServerChain`

Path to server SSL chain file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/ca.pem"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.sslServerKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.httpd.virtualHost.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.name`

Name of the wiki.

**Type:** `string`

**Default:**

```nix
"MediaWiki"
```

**Example:**

```nix
"Foobar Wiki"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.nginx.hostName`

The hostname to use for the nginx virtual host. This is used to generate the nginx configuration.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
wiki.example.com
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.passwordFile`

A file containing the initial password for the administrator account "admin".

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/mediawiki-password"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.passwordSender`

Contact address for password reset.

**Type:** `string`

**Default:**

```nix
if cfg.webserver == "apache" then
  if cfg.httpd.virtualHost.adminAddr != null then
    cfg.httpd.virtualHost.adminAddr
  else
    config.services.httpd.adminAddr else "root@localhost"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.path`

Extra packages to add to the PATH of phpfpm-pool.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [ diffutils imagemagick ]
```

**Example:**

```nix
with pkgs; [ librsvg ]
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.phpPackage`

The php package to use.

**Type:** `package`

**Default:**

```nix
pkgs.php
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.poolConfig`

Options for the MediaWiki PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  pm = "dynamic";
  "pm.max_children" = 32;
  "pm.max_requests" = 500;
  "pm.max_spare_servers" = 4;
  "pm.min_spare_servers" = 2;
  "pm.start_servers" = 2;
}
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.skins`

Attribute set of paths whose content is copied to the `skins` subdirectory of the MediaWiki installation in addition to the default skins.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.uploadsDir`

This directory is used for uploads of pictures. The directory passed here is automatically created and permissions adjusted as required.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/lib/mediawiki/uploads"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.url`

URL of the wiki.

**Type:** `string`

**Default:**

```nix
''
  if "mediawiki uses ssl" then "{"https" else "http"}://''${cfg.hostName}" else "http://localhost";
''
```

**Example:**

```nix
"https://wiki.example.org"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)

## `services.mediawiki.webserver`

Webserver to use.

**Type:** `one of "apache", "none", "nginx"`

**Default:**

```nix
"apache"
```

**Declared in:** [nixos/modules/services/web-apps/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediawiki.nix)
