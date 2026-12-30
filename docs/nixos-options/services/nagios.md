---
title: "services.nagios"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nagios"
license: "MIT"
options: 41
---

# services.nagios

## `services.nagios.enable`

Whether to enable [Nagios](https://www.nagios.org/) to monitor your system or network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.enableWebInterface`

Whether to enable the Nagios web interface. You should also enable Apache ([`services.httpd.enable`](httpd.md#serviceshttpdenable)).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.cgiConfigFile`

Derivation for the configuration file of Nagios CGI scripts that can be used in web servers for running the Nagios web interface.

**Type:** `package`

**Default:**

```nix
nagiosCGICfgFile
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.extraConfig`

Configuration to add to /etc/nagios.cfg

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  debug_file = "/var/log/nagios/debug.log";
  debug_level = "-1";
}
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.mainConfigFile`

If non-null, overrides the main configuration file of Nagios.

**Type:** `null or package`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.objectDefs`

A list of Nagios object configuration files that must define the hosts, host groups, services and contacts for the network that you want Nagios to monitor.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ ./objects.cfg ]
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.plugins`

Packages to be added to the Nagios `PATH`. Typically used to add plugins, but can be anything.

**Type:** `list of package`

**Default:**

```nix
[pkgs.monitoring-plugins pkgs.msmtp pkgs.mailutils]
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.validateConfig`

if true, the syntax of the nagios configuration file is checked at build time

**Type:** `boolean`

**Default:**

```nix
pkgs.stdenv.hostPlatform == pkgs.stdenv.buildPlatform
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost`

Apache configuration can be done by adapting [`services.httpd.virtualHosts`](httpd.md#serviceshttpdvirtualhosts). See [`services.httpd.virtualHosts`](httpd.md#serviceshttpdvirtualhosts) for further information.

**Type:** `submodule`

**Example:**

```nix
{ hostName = "example.org";
  adminAddr = "webmaster@example.org";
  enableSSL = true;
  sslServerCert = "/var/lib/acme/example.org/full.pem";
  sslServerKey = "/var/lib/acme/example.org/key.pem";
}
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.enableUserDir`

Whether to enable serving `~/public_html` as `/~«username»`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.acmeRoot`

Directory for the acme challenge which is PUBLIC, don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.adminAddr`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.documentRoot`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.extraConfig`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.forceSSL`

Whether to add a separate nginx server block that permanently redirects (301) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.globalRedirect`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.hostName`

Canonical hostname for the server.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.http2`

Whether to enable HTTP 2. HTTP/2 is supported in all multi-processing modules that come with httpd. *However, if you use the prefork mpm, there will be severe restrictions.* Refer to <https://httpd.apache.org/docs/2.4/howto/http2.html#mpm-config> for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.listen`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.listen.*.ip`

IP to listen on. 0.0.0.0 for IPv4 only, \* for all.

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.listen.*.port`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.listen.*.ssl`

Whether to enable SSL (https) support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.listenAddresses`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.locations`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.locations.<name>.alias`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.locations.<name>.index`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.locations.<name>.proxyPass`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.logFormat`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.robotsEntries`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.servedDirs`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.servedFiles`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.serverAliases`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.sslServerCert`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.sslServerChain`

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

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.sslServerKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)

## `services.nagios.virtualHost.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/nagios.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nagios.nix)
