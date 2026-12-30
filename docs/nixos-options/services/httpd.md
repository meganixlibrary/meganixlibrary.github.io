---
title: "services.httpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.httpd"
license: "MIT"
options: 56
---

# services.httpd

## `services.httpd.enable`

Whether to enable the Apache HTTP Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.enableMellon`

Whether to enable the mod_auth_mellon module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.enablePHP`

Whether to enable the PHP module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.enablePerl`

Whether to enable the Perl module (mod_perl).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.package`

The apacheHttpd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.apacheHttpd
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.adminAddr`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.configFile`

Override the configuration file used by Apache. By default, NixOS generates one automatically.

**Type:** `absolute path`

**Default:**

```nix
confFile
```

**Example:**

```nix
pkgs.writeText "httpd.conf" "# my custom config file ..."
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.customLogFormat`

Defines a custom Apache HTTPD access log format string.

This option is only consulted when `logFormat` is set to `custom`. The value must be a valid Apache `LogFormat` specification and will be registered under the symbolic name `custom`.

See <https://httpd.apache.org/docs/2.4/logs.html#formats> for the formal definition of log format directives.

**Type:** `string`

**Default:**

```nix
null
```

**Example:**

```nix
"%{X-Forwarded-For}i %l %u %t \\\"%r\\\" %>s %b"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.extraConfig`

Configuration lines appended to the generated Apache configuration file. Note that this mechanism will not work when `configFile` is overridden.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.extraModules`

Additional Apache modules to be used. These can be specified as a string in the case of modules distributed with Apache, or as an attribute set specifying the `name` and `path` of the module.

**Type:** `list of unspecified value`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "proxy_connect"
  { name = "jk"; path = "${pkgs.apacheHttpdPackages.mod_jk}/modules/mod_jk.so"; }
]
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.group`

Group under which httpd children processes run.

**Type:** `string`

**Default:**

```nix
"wwwrun"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.logDir`

Directory for Apache's log files. It is created automatically.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/httpd"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.logFormat`

Selects the access log format written to log files.

The values `combined`, `common`, `referer`, and `agent` correspond to predefined Apache HTTPD log formats. Setting the value to `custom` enables the use of a user-defined format string specified via `customLogFormat`. The value `none` disables access logging entirely.

Further details on Apache log formats are available at <https://httpd.apache.org/docs/2.4/logs.html>.

**Type:** `one of "combined", "common", "referer", "agent", "custom", "none"`

**Default:**

```nix
"common"
```

**Example:**

```nix
"custom"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.logLevel`

Controls the verbosity of the ErrorLog. See <https://httpd.apache.org/docs/2.4/mod/core.html#loglevel> for more details.

**Type:** `null or one of "emerg", "alert", "crit", "error", "warn", "notice", "info", "debug", "trace1", "trace2", "trace3", "trace4", "trace5", "trace6", "trace7", "trace8"`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"crit"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.logPerVirtualHost`

If enabled, each virtual host gets its own `access.log` and `error.log`, namely suffixed by the `hostName` of the virtual host.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.maxClients`

Maximum number of httpd processes (prefork)

**Type:** `positive integer, meaning >0`

**Default:**

```nix
150
```

**Example:**

```nix
8
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.maxRequestsPerChild`

Maximum number of httpd requests answered per httpd child (prefork), 0 means unlimited.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Example:**

```nix
500
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.mpm`

Multi-processing module to be used by Apache. Available modules are `prefork` (handles each request in a separate child process), `worker` (hybrid approach that starts a number of child processes each running a number of threads) and `event` (the default; a recent variant of `worker` that handles persistent connections more efficiently).

**Type:** `one of "event", "prefork", "worker"`

**Default:**

```nix
"event"
```

**Example:**

```nix
"worker"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.phpOptions`

Structured options appended to the PHP configuration file `php.ini`.

For backwards compatibility, a string in `php.ini` format is also accepted, but deprecated. It will be removed in a future release. Please migrate to the attribute set format:

```nix
{
  services.httpd.phpOptions = {
    "date.timezone" = "CET";
  };
}
```

**Type:** `strings concatenated with "\n" or attribute set of (null or boolean or signed integer or floating point number or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "date.timezone" = "CET";
}
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.phpPackage`

The php package to use.

**Type:** `package`

**Default:**

```nix
pkgs.php
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.sslCiphers`

Cipher Suite available for negotiation in SSL proxy handshake.

**Type:** `string`

**Default:**

```nix
"HIGH:!aNULL:!MD5:!EXP"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.sslProtocols`

Allowed SSL/TLS protocol versions.

**Type:** `string`

**Default:**

```nix
"All -SSLv2 -SSLv3 -TLSv1 -TLSv1.1"
```

**Example:**

```nix
"All -SSLv2 -SSLv3"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.user`

User account under which httpd children processes run.

If you require the main httpd process to run as `root` add the following configuration:

```
systemd.services.httpd.serviceConfig.User = lib.mkForce "root";
```

**Type:** `string`

**Default:**

```nix
"wwwrun"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts`

Specification of the virtual hosts served by Apache. Each element should be an attribute set specifying the configuration of the virtual host.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  localhost = {
    documentRoot = "${package.out}/htdocs";
  };
}
```

**Example:**

```nix
{
  "foo.example.com" = {
    forceSSL = true;
    documentRoot = "/var/www/foo.example.com"
  };
  "bar.example.com" = {
    addSSL = true;
    documentRoot = "/var/www/bar.example.com";
  };
}
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.enableUserDir`

Whether to enable serving `~/public_html` as `/~«username»`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.acmeRoot`

Directory for the acme challenge which is PUBLIC, don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.adminAddr`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.documentRoot`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.extraConfig`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.forceSSL`

Whether to add a separate nginx server block that permanently redirects (301) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.globalRedirect`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.hostName`

Canonical hostname for the server.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.http2`

Whether to enable HTTP 2. HTTP/2 is supported in all multi-processing modules that come with httpd. *However, if you use the prefork mpm, there will be severe restrictions.* Refer to <https://httpd.apache.org/docs/2.4/howto/http2.html#mpm-config> for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.listen`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.listen.*.ip`

IP to listen on. 0.0.0.0 for IPv4 only, \* for all.

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.listen.*.port`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.listen.*.ssl`

Whether to enable SSL (https) support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.listenAddresses`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.locations`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.locations.<name>.alias`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.locations.<name>.index`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.locations.<name>.proxyPass`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.logFormat`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.robotsEntries`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.servedDirs`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.servedFiles`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.serverAliases`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.sslServerCert`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.sslServerChain`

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

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.sslServerKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)

## `services.httpd.virtualHosts.<name>.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/apache-httpd/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/apache-httpd/default.nix)
