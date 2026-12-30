---
title: "services.strichliste"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.strichliste"
license: "MIT"
options: 86
---

# services.strichliste

## `services.strichliste.enable`

Whether to enable strichliste, a web based tally sheet..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.packages.backend`

The strichliste package to use.

**Type:** `package`

**Default:**

```nix
pkgs.strichliste
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.packages.frontend`

The strichliste-frontend package to use.

**Type:** `package`

**Default:**

```nix
<derivation strichliste-frontend-2.1.0>
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.domain`

Domain name used to configure the webserver virtual host.

**Type:** `string`

**Example:**

```nix
"strichliste.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.environment`

Environment variables consumed by Symfony.

See <https://github.com/strichliste/strichliste-backend/blob/v2.1.0/.env.dist> for possible options.

**Type:** `open submodule of (attribute set)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.environment.APP_CACHE_DIR`

Directory used for caching.

**Type:** `absolute path`

**Default:**

```nix
"/var/cache/strichliste"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.environment.APP_ENV`

The active environment.

**Type:** `string`

**Default:**

```nix
"prod"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.environment.APP_LOG_DIR`

Directory to write logs.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/strichliste"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.environment.CORS_ALLOW_ORIGIN`

Regular expression defining the allowed CORS origins.

**Type:** `string`

**Default:**

```nix
^https?://$${config.services.strichliste.domain}(:[0-9]+)?$
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.environment.DATABASE_URL`

See <https://www.doctrine-project.org/projects/doctrine-dbal/en/3.9/reference/configuration.html#connecting-using-a-url> for more URL examples.

**Type:** `string`

**Default:**

```nix
"sqlite:////var/lib/strichliste/db.sqlite"
```

**Example:**

```nix
"postgresql://strichliste@localhost/strichliste?host=/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.environmentFiles`

Environment files to configure Symfony.

See <https://github.com/strichliste/strichliste-backend/blob/v2.1.0/.env.dist> for possible options.

> **Important:** You should configure `APP_SECRET` here.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/strichliste.env"
]
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.enable`

Whether to enable and configure an nginx vhost to serve strichliste.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost`

Nginx virtual settings to allow direct customization of its settings.

**Type:** `submodule`

**Example:**

```nix
{
  enableACME = true;
  forceSSL = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.acmeFallbackHost`

Host which to proxy requests to if ACME challenge is not found. Useful if you want multiple hosts to be able to verify the same domain name.

With this option, you could request certificates for the present domain with an ACME client that is running on another host, which you would specify here.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.acmeRoot`

Directory for the ACME challenge, which is **public**. Don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.basicAuth`

Basic Auth protection for a vhost.

WARNING: This is implemented to store the password in plain text in the Nix store.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user = "password";
};
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.default`

Makes this vhost the default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.extraConfig`

These lines go to the end of the vhost verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.forceSSL`

Whether to add a separate nginx server block that redirects (defaults to 301, configurable with `redirectCode`) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.globalRedirect`

If set, all requests for this host are redirected (defaults to 301, configurable with `redirectCode`) to the given hostname.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"newserver.example.org"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.http2`

Whether to enable the HTTP/2 protocol. Note that (as of writing) due to nginx's implementation, to disable HTTP/2 you have to disable it on all vhosts that use a given IP address / port. If there is one server block configured to enable http2, then it is enabled for all server blocks on this IP. See <https://stackoverflow.com/a/39466948/263061>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.http3`

Whether to enable the HTTP/3 protocol. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that HTTP/3 support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/> HTTP/3 availability must be manually advertised, preferably in each location block.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.http3_hq`

Whether to enable the HTTP/0.9 protocol negotiation used in QUIC interoperability tests. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that special application protocol support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.kTLS`

Whether to enable kTLS support. Implementing TLS in the kernel (kTLS) improves performance by significantly reducing the need for copying operations between user space and the kernel. Required Nginx version 1.21.4 or later.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.listen`

Listen addresses and ports for this virtual host. IPv6 addresses must be enclosed in square brackets. Note: this option overrides `addSSL` and `onlySSL`.

If you only want to set the addresses manually and not the ports, take a look at `listenAddresses`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    addr = "195.154.1.1";
    port = 443;
    ssl = true;
  }
  {
    addr = "192.154.1.1";
    port = 80;
  }
  {
    addr = "unix:/var/run/nginx.sock";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.listen.*.addr`

Listen address.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.listen.*.extraParameters`

Extra parameters of this listen directive.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "backlog=1024"
  "deferred"
]
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.listen.*.port`

Port number to listen on. If unset and the listen address is not a socket then nginx defaults to 80.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.listen.*.proxyProtocol`

Enable PROXY protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.listen.*.ssl`

Enable SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.listenAddresses`

Listen addresses for this virtual host. Compared to `listen` this only sets the addresses and the ports are chosen automatically.

Note: This option overrides `networking.enableIPv6`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "127.0.0.1"
  "[::1]"
]
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations`

Declarative location config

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
};
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.alias`

Alias directory for requests.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/your/alias/directory"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.basicAuth`

Basic Auth protection for a vhost.

WARNING: This is implemented to store the password in plain text in the Nix store.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user = "password";
};
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.fastcgiParams`

FastCGI parameters to override. Unlike in the Nginx configuration file, overriding only some default parameters won't unset the default values for other parameters.

**Type:** `attribute set of (string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.index`

Adds index directive.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"index.php index.html"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.proxyPass`

Adds proxy_pass directive and sets recommended proxy headers if recommendedProxySettings is enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://www.example.org/"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.proxyWebsockets`

Whether to support proxying websocket connections with HTTP/1.1.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.recommendedProxySettings`

Enable recommended proxy settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedProxySettings
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.recommendedUwsgiSettings`

Enable recommended uwsgi settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedUwsgiSettings
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.return`

Adds a return directive, for e.g. redirections.

**Type:** `null or string or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
"301 http://example.com$request_uri"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.root`

Root directory for requests.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/your/root/directory"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.tryFiles`

Adds try_files directive.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"$uri =404"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.useGrpcErrorPages`

Whether to configure error codes to be emitted as gRPC-compatible errors.

Should be set when proxying gRPC, and returning responses from nginx (like when adding authentication).

This defines a few `@grpc-*` locations inside the containing vhost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.locations.<name>.uwsgiPass`

Adds uwsgi_pass directive and sets recommended proxy headers if recommendedUwsgiSettings is enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"unix:/run/example/example.sock"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.quic`

Whether to enable the QUIC transport protocol. Note that QUIC support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.redirectCode`

HTTP status used by `globalRedirect` and `forceSSL`. Possible usecases include temporary (302, 307) redirects, keeping the request method and body (307, 308), or explicitly resetting the method to GET (303). See <https://developer.mozilla.org/en-US/docs/Web/HTTP/Redirections>.

**Type:** `integer between 300 and 399 (both inclusive)`

**Default:**

```nix
301
```

**Example:**

```nix
308
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.rejectSSL`

Whether to listen for and reject all HTTPS connections to this vhost. Useful in [default](nginx/virtualHosts.md#servicesnginxvirtualhostsnamedefault) server blocks to avoid serving the certificate for another vhost. Uses the `ssl_reject_handshake` directive available in nginx versions 1.19.4 and above.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.reuseport`

Create an individual listening socket . It is required to specify only once on one of the hosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.root`

The path of the web root directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/data/webserver/docs"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.serverAliases`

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
  "example.org"
]
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.serverName`

Name of this virtual host. Defaults to attribute name in virtualHosts.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.org"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.sslCertificate`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.sslCertificateKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.sslTrustedCertificate`

Path to root SSL certificate for stapling and client certificates.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.cacert}/etc/ssl/certs/ca-bundle.crt"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.nginx.virtualHost.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings`

The `strichliste.yaml` configuration as a Nix attribute set.

See the [configuration reference](https://github.com/strichliste/strichliste-backend/blob/v2.1.0/docs/Config.md) for possible options.

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.account.boundary.lower`

The credit limit for user accounts.

**Type:** `signed integer`

**Default:**

```nix
-200000
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.account.boundary.upper`

The maximum balance on a user account.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
200000
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.common.idleTimeout`

Time until the app returns to the start page.

**Type:** `signed integer`

**Default:**

```nix
30000
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.i18n.currency.alpha3`

[ISO 4217](https://en.wikipedia.org/wiki/ISO_4217#List_of_ISO_4217_currency_codes) alpha code representing the currency.

**Type:** `string`

**Example:**

```nix
"EUR"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.i18n.currency.name`

Name of the currency.

**Type:** `string`

**Example:**

```nix
"Euro"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.i18n.currency.symbol`

Symbol for the currency.

**Type:** `string`

**Example:**

```nix
"€"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.i18n.language`

Language used throughout the app.

**Type:** `string`

**Default:**

```nix
"en"
```

**Example:**

```nix
"de"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.i18n.timezone`

Timezone used throughout the app, e.g. in the transaction log.

**Type:** `string`

**Default:**

```nix
config.time.timeZone
```

**Example:**

```nix
"Europe/Berlin"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.boundary.lower`

The lowest amount that can be used for payments.

**Type:** `signed integer`

**Default:**

```nix
-2000
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.boundary.upper`

The highest amount that can be used for payment.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
15000
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.deposit.enabled`

Whether to allow money deposits.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.deposit.custom`

Whether to allow custom amounts for deposits.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.deposit.steps`

List of selectable deposit amounts.

This should match your most common coins and banknotes.

**Type:** `list of (signed integer or floating point number)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  0.5
  1
  2
  5
  10
  20
]
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.dispense.enabled`

Whether to allow spending money.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.dispense.custom`

Whether to allow custom spending amounts.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.dispense.steps`

List of selectable spending amounts.

This should match your most common products.

**Type:** `list of (signed integer or floating point number)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  0.5
  1
  2
  5
  10
  20
]
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.splitInvoice.enabled`

Whether to allow splitting invoices.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.transactions.enabled`

Whether to allow transactions between user accounts.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.undo.enabled`

Whether to allow undoing transactions withing the [`services.strichliste.settings.payment.undo.timeout`](#servicesstrichlistesettingspaymentundotimeout) period.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.undo.delete`

Whether to allow deleting within the [`services.strichliste.settings.payment.undo.timeout`](#servicesstrichlistesettingspaymentundotimeout) period.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.payment.undo.timeout`

The time period after creating a transaction in which undoing/deleting remains possible.

The format used is documented in <https://www.php.net/manual/en/dateinterval.createfromdatestring.php>.

**Type:** `string`

**Default:**

```nix
"5 minute"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)

## `services.strichliste.settings.user.stalePeriod`

Duration after which users are listed as inactive.

The format used is documented in <https://www.php.net/manual/en/dateinterval.createfromdatestring.php>.

> **Tip:** This helps unclutter the user listing by prioritizing active users.

**Type:** `string`

**Default:**

```nix
"10 day"
```

**Example:**

```nix
"1 week"
```

**Declared in:** [nixos/modules/services/web-apps/strichliste.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/strichliste.nix)
