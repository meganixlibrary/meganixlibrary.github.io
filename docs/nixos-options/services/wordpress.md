---
title: "services.wordpress"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wordpress"
license: "MIT"
options: 54
---

# services.wordpress

## `services.wordpress.sites`

Specification of one or more WordPress sites to serve

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.package`

The wordpress package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wordpress
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"wordpress"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.database.passwordFile`

A file containing the password corresponding to `database.user`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/wordpress-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.database.socket`

Path to the unix socket file to use for authentication.

**Type:** `null or absolute path`

**Default:**

```nix
/run/mysqld/mysqld.sock
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.database.tablePrefix`

The \$table_prefix is the value placed in the front of your database tables. Change the value if you want to use something other than wp\_ for your database prefix. Typically this is changed if you are installing multiple WordPress blogs in the same database.

See <https://codex.wordpress.org/Editing_wp-config.php#table_prefix>.

**Type:** `string`

**Default:**

```nix
"wp_"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"wordpress"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.extraConfig`

Any additional text to be appended to the wp-config.php configuration file. This is a PHP script. For configuration settings, see <https://codex.wordpress.org/Editing_wp-config.php>.

**Note**: Please pass structured settings via `services.wordpress.sites.‹name›.settings` instead.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  @ini_set( 'log_errors', 'Off' );
  @ini_set( 'display_errors', 'On' );
''
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.finalPackage`

WordPress package with bundled configuration, plugins and themes.

**Type:** `package` (read only)

**Default:**

```nix
pkg name config
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.fontsDir`

This directory is used to download fonts from a remote location, e.g. to host google fonts locally.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/wordpress/‹name›/fonts"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.languages`

List of path(s) to respective language(s) which are copied from the 'languages' directory.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  # Let's package the German language.
  # For other languages try to replace language and country code in the download URL with your desired one.
  # Reference https://translate.wordpress.org for available translations and
  # codes.
  (pkgs.stdenv.mkDerivation {
    name = "language-de";
    src = pkgs.fetchurl {
      url = "https://de.wordpress.org/wordpress-${pkgs.wordpress.version}-de_DE.tar.gz";
      # Name is required to invalidate the hash when wordpress is updated
      name = "wordpress-${pkgs.wordpress.version}-language-de";
      sha256 = "sha256-dlas0rXTSV4JAl8f/UyMbig57yURRYRhTMtJwF9g8h0=";
    };
    installPhase = "mkdir -p $out; cp -r ./wp-content/languages/* $out/";
  })
];
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.mergedConfig`

Read only representation of the final configuration.

**Type:** `unspecified value` (read only)

**Default:**

```nix
{
  DISALLOW_FILE_EDIT = true;
  AUTOMATIC_UPDATER_DISABLED = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.plugins`

Path(s) to respective plugin(s) which are copied from the 'plugins' directory.

> **Note:** These plugins need to be packaged before use, see example.

**Type:** `(attribute set of absolute path) or (list of absolute path) convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  inherit (pkgs.wordpressPackages.plugins) embed-pdf-viewer-plugin;
}
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.poolConfig`

Options for the WordPress PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.settings`

Structural Wordpress configuration. Refer to <https://developer.wordpress.org/apis/wp-config-php> for details and supported values.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  WP_DEFAULT_THEME = "twentytwentytwo";
  WP_SITEURL = "https://example.org";
  WP_HOME = "https://example.org";
  WP_DEBUG = true;
  WP_DEBUG_DISPLAY = true;
  WPLANG = "de_DE";
  FORCE_SSL_ADMIN = true;
  AUTOMATIC_UPDATER_DISABLED = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.themes`

Path(s) to respective theme(s) which are copied from the 'theme' directory.

> **Note:** These themes need to be packaged before use, see example.

**Type:** `(attribute set of absolute path) or (list of absolute path) convertible to it`

**Default:**

```nix
{ inherit (pkgs.wordpressPackages.themes) twentytwentyfive; }
```

**Example:**

```nix
{
  inherit (pkgs.wordpressPackages.themes) responsive-theme;
}
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.uploadsDir`

This directory is used for uploads of pictures. The directory passed here is automatically created and permissions adjusted as required.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/wordpress/‹name›/uploads"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.enableUserDir`

Whether to enable serving `~/public_html` as `/~«username»`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.acmeRoot`

Directory for the acme challenge which is PUBLIC, don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.adminAddr`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.documentRoot`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.extraConfig`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.forceSSL`

Whether to add a separate nginx server block that permanently redirects (301) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.globalRedirect`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.hostName`

Canonical hostname for the server.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.http2`

Whether to enable HTTP 2. HTTP/2 is supported in all multi-processing modules that come with httpd. *However, if you use the prefork mpm, there will be severe restrictions.* Refer to <https://httpd.apache.org/docs/2.4/howto/http2.html#mpm-config> for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.listen`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.listen.*.ip`

IP to listen on. 0.0.0.0 for IPv4 only, \* for all.

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.listen.*.port`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.listen.*.ssl`

Whether to enable SSL (https) support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.listenAddresses`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.locations`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.locations.<name>.alias`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.locations.<name>.index`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.locations.<name>.proxyPass`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.logFormat`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.robotsEntries`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.servedDirs`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.servedFiles`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.serverAliases`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.sslServerCert`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.sslServerChain`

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

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.sslServerKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.sites.<name>.virtualHost.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)

## `services.wordpress.webserver`

Whether to use apache2 or nginx for virtual host management.

Further nginx configuration can be done by adapting `services.nginx.virtualHosts.<name>`. See [`services.nginx.virtualHosts`](nginx/virtualHosts.md#servicesnginxvirtualhosts-1) for further information.

Further apache2 configuration can be done by adapting `services.httpd.virtualHosts.<name>`. See [`services.httpd.virtualHosts`](httpd.md#serviceshttpdvirtualhosts) for further information.

**Type:** `one of "httpd", "nginx", "caddy"`

**Default:**

```nix
"httpd"
```

**Declared in:** [nixos/modules/services/web-apps/wordpress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wordpress.nix)
