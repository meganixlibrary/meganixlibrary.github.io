---
title: "services.grimmory"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.grimmory"
license: "MIT"
options: 79
---

# services.grimmory

## `services.grimmory.enable`

Whether to enable Whether to enable Grimmory Server..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.package`

The grimmory package to use.

**Type:** `package`

**Default:**

```nix
pkgs.grimmory
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.bookdropDir`

Path to directory where Grimmory watches for books to import. (`APP_BOOKDROP_FOLDER`)

**Type:** `string`

**Default:**

```nix
"\${cfg.stateDir}/bookdrop"
```

**Example:**

```nix
"/bookdrop"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.booksDir`

Path to root directory of book library.

**Type:** `string`

**Default:**

```nix
"\${cfg.stateDir}/books"
```

**Example:**

```nix
"/books"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.caddy.enable`

Whether to enable a virtualhost to serve Grimmory through caddy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.caddy.virtualHost`

Extra configuration for the caddy virtualhost for Grimmory.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  serverAliases = [ "grimmory.${config.networking.domain}" ];
}
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.caddy.virtualHost.extraConfig`

Additional lines of configuration appended to this virtual host in the automatically generated `Caddyfile`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.caddy.virtualHost.hostName`

Canonical hostname for the server.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.caddy.virtualHost.listenAddresses`

A list of host interfaces to bind to for this virtual host.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "127.0.0.1"
  "::1"
]
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.caddy.virtualHost.logFormat`

Configuration for HTTP request logging (also known as access logs). See <https://caddyserver.com/docs/caddyfile/directives/log#log> for details.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
''
  output file ''${config.services.caddy.logDir}/access-''${hostName}.log
''
```

**Example:**

```nix
mkForce ''
  output discard
'';
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.caddy.virtualHost.serverAliases`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.caddy.virtualHost.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is mostly useful if you use DNS challenges but Caddy does not currently support your provider.

*Note that this option does not create any certificates, nor does it add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.database.createLocally`

Create a local MariaDB database and user for Grimmory via `services.mysql`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.database.host`

MySQL Database host (`DATABASE_HOST`)

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.database.name`

MySQL database name that holds Grimmory's data. (`DATABASE_NAME`)

**Type:** `string`

**Default:**

```nix
"grimmory"
```

**Example:**

```nix
"booklore"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.database.passwordFile`

A file containing the password for the database named `database.name`.

> A password file is currently required, but should be avoidable in a future release

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/grimmory-db-password"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.database.port`

MySQL Database port (`DATABASE_PORT`)

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.database.user`

Name of the user with all permissions to the Grimmory MySQL database. (`DATABASE_USERNAME`)

**Type:** `string`

**Default:**

```nix
"grimmory"
```

**Example:**

```nix
"booklore"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.domain`

Domain to use for the virtualhost to serve Grimmory at.

**Type:** `string`

**Example:**

```nix
grimmory.${config.networking.domain}
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.environment`

Environment variables passed passed into the backend server.

Some variables are defined here: <https://grimmory.org/docs/installation>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  FORCE_DISABLE_OIDC = "true";
}
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.environmentFile`

Optional path to an `EnvironmentFile` to configure or add secrets to Grimmory service.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.extraArgs`

Additional command-line arguments passed verbatim to grimmory after -jar grimmory.jar

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--debug"
]
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.group`

Group under which Grimmory runs.

**Type:** `string`

**Default:**

```nix
"grimmory"
```

**Example:**

```nix
"media"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.host`

Listen address which Grimmory should listen on. (`SERVER_ADDRESS`)

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.enable`

Whether to enable a virtualhost to serve Grimmory through nginx.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost`

Extra configuration for the nginx virtualhost for Grimmory.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  serverAliases = [ "grimmory.${config.networking.domain}" ];
}
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.acmeFallbackHost`

Host which to proxy requests to if ACME challenge is not found. Useful if you want multiple hosts to be able to verify the same domain name.

With this option, you could request certificates for the present domain with an ACME client that is running on another host, which you would specify here.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.acmeRoot`

Directory for the ACME challenge, which is **public**. Don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.basicAuth`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.default`

Makes this vhost the default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.extraConfig`

These lines go to the end of the vhost verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.forceSSL`

Whether to add a separate nginx server block that redirects (defaults to 301, configurable with `redirectCode`) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.globalRedirect`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.http2`

Whether to enable the HTTP/2 protocol. Note that (as of writing) due to nginx's implementation, to disable HTTP/2 you have to disable it on all vhosts that use a given IP address / port. If there is one server block configured to enable http2, then it is enabled for all server blocks on this IP. See <https://stackoverflow.com/a/39466948/263061>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.http3`

Whether to enable the HTTP/3 protocol. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that HTTP/3 support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/> HTTP/3 availability must be manually advertised, preferably in each location block.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.http3_hq`

Whether to enable the HTTP/0.9 protocol negotiation used in QUIC interoperability tests. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that special application protocol support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.kTLS`

Whether to enable kTLS support. Implementing TLS in the kernel (kTLS) improves performance by significantly reducing the need for copying operations between user space and the kernel. Required Nginx version 1.21.4 or later.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.listen`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.listen.*.addr`

Listen address.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.listen.*.extraParameters`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.listen.*.port`

Port number to listen on. If unset and the listen address is not a socket then nginx defaults to 80.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.listen.*.proxyProtocol`

Enable PROXY protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.listen.*.ssl`

Enable SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.listenAddresses`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.alias`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.basicAuth`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.fastcgiParams`

FastCGI parameters to override. Unlike in the Nginx configuration file, overriding only some default parameters won't unset the default values for other parameters.

**Type:** `attribute set of (string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.index`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.proxyPass`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.proxyWebsockets`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.recommendedProxySettings`

Enable recommended proxy settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedProxySettings
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.recommendedUwsgiSettings`

Enable recommended uwsgi settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedUwsgiSettings
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.return`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.root`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.tryFiles`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.useGrpcErrorPages`

Whether to configure error codes to be emitted as gRPC-compatible errors.

Should be set when proxying gRPC, and returning responses from nginx (like when adding authentication).

This defines a few `@grpc-*` locations inside the containing vhost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.locations.<name>.uwsgiPass`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.quic`

Whether to enable the QUIC transport protocol. Note that QUIC support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.redirectCode`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.rejectSSL`

Whether to listen for and reject all HTTPS connections to this vhost. Useful in [default](nginx/virtualHosts.md#servicesnginxvirtualhostsnamedefault) server blocks to avoid serving the certificate for another vhost. Uses the `ssl_reject_handshake` directive available in nginx versions 1.19.4 and above.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.reuseport`

Create an individual listening socket . It is required to specify only once on one of the hosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.root`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.serverAliases`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.serverName`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.sslCertificate`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.sslCertificateKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.sslTrustedCertificate`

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

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.nginx.virtualHost.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.port`

Port on which Grimmory should listen on. (`BOOKLORE_PORT`)

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6060
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.stateDir`

State and configuration directory Grimmory will use. (`APP_PATH_CONFIG`)

**Type:** `string`

**Default:**

```nix
"/var/lib/grimmory"
```

**Example:**

```nix
"/grimmory"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)

## `services.grimmory.user`

User account under which Grimmory runs.

**Type:** `string`

**Default:**

```nix
"grimmory"
```

**Example:**

```nix
"media"
```

**Declared in:** [nixos/modules/services/web-apps/grimmory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grimmory.nix)
