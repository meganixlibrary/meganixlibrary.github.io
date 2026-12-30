---
title: "services.drupal"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.drupal"
license: "MIT"
options: 58
---

# services.drupal

## `services.drupal.enable`

Whether to enable drupal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.package`

The drupal package to use.

**Type:** `package`

**Default:**

```nix
pkgs.drupal
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites`

Specification of one or more Drupal sites to serve

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  localhost = {
    enable = true;
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.enable`

Whether to enable Drupal web application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.package`

The drupal package to use.

**Type:** `package`

**Default:**

```nix
pkgs.drupal
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.configRoot`

An optional path string with a leading slash indicating the location of the config sync directory on the Drupal package. Your package will probably have a config sync directory if it has been significantly customized.

The path must be relative to the project root directory.

This option differs from the `configSyncDir` option, which tells this service where to create a user-writeable config directory on NixOS.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/config"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.configSyncDir`

The location of the user-managed Drupal config sync directory. Drupal will both read from and write to this directory when executing configuration management operations.

This option differs from the `configRoot` option, which this service uses to discover the location of the config sync directory in the package's source code.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/drupal/<name>/config/sync"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"drupal"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.database.passwordFile`

A file containing the password corresponding to `database.user`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/database-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.database.socket`

Path to the unix socket file to use for authentication.

**Type:** `null or absolute path`

**Default:**

```nix
/run/mysqld/mysqld.sock
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.database.tablePrefix`

The \$table_prefix is the value placed in the front of your database tables. Change the value if you want to use something other than dp\_ for your database prefix. Typically this is changed if you are installing multiple Drupal sites in the same database.

**Type:** `string`

**Default:**

```nix
"dp_"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"drupal"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.extraConfig`

Extra configuration values that you want to insert into settings.php. All configuration must be written as PHP script.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  $config['user.settings']['anonymous'] = 'Visitor';
  $settings['entity_update_backup'] = TRUE;
''
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.filesDir`

The location of the Drupal files directory.

Many of the files in this directory are variable, so they must be located in a location writeable by users of the webgroup.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/drupal/<name>/sites/default/files"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.modulesDir`

The location for users to manually install Drupal modules.

Note: in most instances, it is preferable to install modules using composer, or to package them with your source code repository, if you are using a custom Drupal.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/drupal/<name>/modules"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.phpOptions`

Options for PHP's php.ini file for this Drupal site.

**Type:** `attribute set of (null or boolean or signed integer or floating point number or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "opcache.interned_strings_buffer" = 8;
  "opcache.max_accelerated_files" = 10000;
  "opcache.memory_consumption" = 128;
  "opcache.revalidate_freq" = 15;
  "opcache.fast_shutdown" = 1;
}
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.poolConfig`

Options for the Drupal PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.privateFilesDir`

The location of the Drupal private files directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/drupal/<name>/private"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.stateDir`

The location of the user-managed Drupal site state directory. This directory will contain the settings and configuration files for your Drupal instance. It may also contain your files directory if the `filesDir` option remains unchanged.

Many of the files in this directory are variable, so they must be located in a location writeable by users of the webgroup.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/drupal/<name>"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.themesDir`

The location for users to manually install Drupal themes.

Note: in most instances, it is preferable to install themes using composer, or to package them with your source code repository, if you are using a custom Drupal.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/drupal/<name>/themes"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost`

Apache configuration can be done by adapting [`services.httpd.virtualHosts`](httpd.md#serviceshttpdvirtualhosts).

**Type:** `submodule`

**Example:**

```nix
{
  adminAddr = "webmaster@example.org";
  forceSSL = true;
  enableACME = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.enableUserDir`

Whether to enable serving `~/public_html` as `/~«username»`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.acmeRoot`

Directory for the acme challenge which is PUBLIC, don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.adminAddr`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.documentRoot`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.extraConfig`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.forceSSL`

Whether to add a separate nginx server block that permanently redirects (301) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.globalRedirect`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.hostName`

Canonical hostname for the server.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.http2`

Whether to enable HTTP 2. HTTP/2 is supported in all multi-processing modules that come with httpd. *However, if you use the prefork mpm, there will be severe restrictions.* Refer to <https://httpd.apache.org/docs/2.4/howto/http2.html#mpm-config> for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.listen`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.listen.*.ip`

IP to listen on. 0.0.0.0 for IPv4 only, \* for all.

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.listen.*.port`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.listen.*.ssl`

Whether to enable SSL (https) support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.listenAddresses`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.locations`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.locations.<name>.alias`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.locations.<name>.index`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.locations.<name>.proxyPass`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.logFormat`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.robotsEntries`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.servedDirs`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.servedFiles`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.serverAliases`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.sslServerCert`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.sslServerChain`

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

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.sslServerKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.virtualHost.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.sites.<name>.webRoot`

An optional path string with a leading slash indicating the location of the Drupal webroot in your package's source code.

The path relative to the project root directory.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/web"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)

## `services.drupal.webserver`

Whether to use nginx or caddy for virtual host management.

Further nginx configuration can be done by adapting `services.nginx.virtualHosts.<name>`. See [`services.nginx.virtualHosts`](nginx/virtualHosts.md#servicesnginxvirtualhosts-1) for further information.

Further caddy configuration can be done by adapting `services.caddy.virtualHosts.<name>`. See [`services.caddy.virtualHosts`](caddy.md#servicescaddyvirtualhosts) for further information.

**Type:** `one of "nginx", "caddy"`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/web-apps/drupal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drupal.nix)
