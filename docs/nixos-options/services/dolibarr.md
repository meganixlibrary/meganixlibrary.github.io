---
title: "services.dolibarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dolibarr"
license: "MIT"
options: 87
---

# services.dolibarr

## `services.dolibarr.enable`

Whether to enable dolibarr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.package`

The dolibarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dolibarr
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"dolibarr"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.database.passwordFile`

Database password file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/dolibarr-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.database.type`

Database engine to use.

**Type:** `one of "mysql", "postgresql"`

**Default:**

```nix
"mysql"
```

**Example:**

```nix
"postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.database.user`

Database username.

**Type:** `string`

**Default:**

```nix
"dolibarr"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.domain`

Domain name of your server.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.group`

Group account under which dolibarr runs.

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise you are responsible for ensuring the group exists before the dolibarr application starts.

**Type:** `string`

**Default:**

```nix
"dolibarr"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o`

With this option, you can customize an H2O virtual host which already has sensible defaults for Dolibarr. Set to `{ }` if you do not need any customization to the virtual host. If enabled, then by default, the `serverName` is `${domain}`, If this is set to `null` (the default), no H2O `hosts` will be configured.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  acme.enable = true;
  tls.policy = "force";
  compress = "ON";
}
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.acme`

ACME options for virtual host.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.acme.enable`

Whether to ask Let’s Encrypt to sign a certificate for this virtual host. Alternatively, an existing host can be used thru `acme.useHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.acme.root`

Directory for the ACME challenge, which is **public**. Don’t put certs or keys in here. Set to `null` to inherit from config.security.acme.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.acme.useHost`

An existing Let’s Encrypt certificate to use for this virtual host. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `acme.enable`. Note that this option neither creates any certificates nor does it add subdomains to existing ones — you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.host`

Set the host address for this virtual host. If unset, the default is to listen on all network interfaces.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.http`

HTTP options for virtual host

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.http.port`

Override the default HTTP port for this virtual host.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.h2o.defaultHTTPListenPort
```

**Example:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.serverAliases`

Additional names of virtual hosts served by this virtual host configuration.

**Type:** `list of non-empty string`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.serverName`

Server name to be used for this virtual host. Defaults to attribute name in hosts.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.org"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.settings`

Attrset to be transformed into YAML for host config. Note that the HTTP / TLS configurations will override these config values. See <https://h2o.examp1e.net/configure/base_directives.html#hosts>.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls`

TLS options for virtual host

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.extraSettings`

Additional TLS/SSL-related configuration options. See <https://h2o.examp1e.net/configure/base_directives.html#listen-ssl>.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  minimum-version = "TLSv1.3";
}
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.identity`

Key / certificate pairs for the virtual host.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    key-file = "/path/to/rsa.key";
    certificate-file = "/path/to/rsa.crt";
  }
  {
    key-file = "/path/to/ecdsa.key";
    certificate-file = "/path/to/ecdsa.crt";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.identity.*.certificate-file`

Path to certificate file. See <https://h2o.examp1e.net/configure/base_directives.html#certificate-file>.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.identity.*.key-file`

Path to key file. See <https://h2o.examp1e.net/configure/base_directives.html#key-file>.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.policy`

`add` will additionally listen for TLS connections. `only` will disable TLS connections. `force` will redirect non-TLS traffic to the TLS connection.

**Type:** `one of "add", "only", "force"`

**Example:**

```nix
"force"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.port`

Override the default TLS port for this virtual host.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.h2o.defaultTLSListenPort
```

**Example:**

```nix
8443
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.quic`

Enables HTTP/3 over QUIC on the UDP port for TLS. The attrset provides fine-turning for QUIC behavior, but can be empty. See <https://h2o.examp1e.net/configure/http3_directives.html#quic-attributes>.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  amp-limit = 2;
  handshake-timeout-rtt-multiplier = 300;
  retry = "ON";
}
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.recommendations`

By default, H2O, without prejudice, will use as many TLS versions & cipher suites as it & the TLS library (OpenSSL) can support. The user is expected to hone settings for the security of their server. Setting some constraints is recommended, & if unsure about what TLS settings to use, this option gives curated TLS settings recommendations from Mozilla’s ‘SSL Configuration Generator’ project (see <https://ssl-config.mozilla.org>) or read more at Mozilla’s Wiki (see <https://wiki.mozilla.org/Security/Server_Side_TLS>).

- modern

  Services with clients that support TLS 1.3 & don’t need backward compatibility

- intermediate

  General-purpose servers with a variety of clients, recommended for almost all systems

The default for all virtual hosts can be set with services.h2o.defaultTLSRecommendations, but this value can be overridden on a per-host basis using services.h2o.hosts.\<name>.tls.recommmendations. The settings will also be overidden by manual values set with services.settings.h2o.hosts.\<name>.tls.extraSettings.

NOTE: older/weaker ciphers might require overriding the OpenSSL version of H2O (such as `openssl_legacy`). This can be done with sevices.settings.h2o.package.

**Type:** `null or one of "modern", "intermediate"`

**Default:**

```nix
null
```

**Example:**

```nix
"intermediate"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.h2o.tls.redirectCode`

HTTP status used by `globalRedirect` & `forceSSL`. Possible usecases include temporary (302, 307) redirects, keeping the request method & body (307, 308), or explicitly resetting the method to GET (303). See <https://developer.mozilla.org/en-US/docs/Web/HTTP/Redirections>.

**Type:** `integer between 300 and 399 (both inclusive)`

**Default:**

```nix
301
```

**Example:**

```nix
308
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx`

With this option, you can customize an nginx virtual host which already has sensible defaults for Dolibarr. Set to {} if you do not need any customization to the virtual host. If enabled, then by default, the `serverName` is `${domain}`, SSL is active, and certificates are acquired via ACME. If this is set to null (the default), no nginx virtualHost will be configured.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  serverAliases = [
    "dolibarr.${config.networking.domain}"
    "erp.${config.networking.domain}"
  ];
  enableACME = false;
}
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.acmeFallbackHost`

Host which to proxy requests to if ACME challenge is not found. Useful if you want multiple hosts to be able to verify the same domain name.

With this option, you could request certificates for the present domain with an ACME client that is running on another host, which you would specify here.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.acmeRoot`

Directory for the ACME challenge, which is **public**. Don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.basicAuth`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.default`

Makes this vhost the default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.extraConfig`

These lines go to the end of the vhost verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.forceSSL`

Whether to add a separate nginx server block that redirects (defaults to 301, configurable with `redirectCode`) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.globalRedirect`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.http2`

Whether to enable the HTTP/2 protocol. Note that (as of writing) due to nginx's implementation, to disable HTTP/2 you have to disable it on all vhosts that use a given IP address / port. If there is one server block configured to enable http2, then it is enabled for all server blocks on this IP. See <https://stackoverflow.com/a/39466948/263061>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.http3`

Whether to enable the HTTP/3 protocol. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that HTTP/3 support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/> HTTP/3 availability must be manually advertised, preferably in each location block.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.http3_hq`

Whether to enable the HTTP/0.9 protocol negotiation used in QUIC interoperability tests. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that special application protocol support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.kTLS`

Whether to enable kTLS support. Implementing TLS in the kernel (kTLS) improves performance by significantly reducing the need for copying operations between user space and the kernel. Required Nginx version 1.21.4 or later.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.listen`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.listen.*.addr`

Listen address.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.listen.*.extraParameters`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.listen.*.port`

Port number to listen on. If unset and the listen address is not a socket then nginx defaults to 80.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.listen.*.proxyProtocol`

Enable PROXY protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.listen.*.ssl`

Enable SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.listenAddresses`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.alias`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.basicAuth`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.fastcgiParams`

FastCGI parameters to override. Unlike in the Nginx configuration file, overriding only some default parameters won't unset the default values for other parameters.

**Type:** `attribute set of (string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.index`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.proxyPass`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.proxyWebsockets`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.recommendedProxySettings`

Enable recommended proxy settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedProxySettings
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.recommendedUwsgiSettings`

Enable recommended uwsgi settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedUwsgiSettings
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.return`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.root`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.tryFiles`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.useGrpcErrorPages`

Whether to configure error codes to be emitted as gRPC-compatible errors.

Should be set when proxying gRPC, and returning responses from nginx (like when adding authentication).

This defines a few `@grpc-*` locations inside the containing vhost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.locations.<name>.uwsgiPass`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.quic`

Whether to enable the QUIC transport protocol. Note that QUIC support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.redirectCode`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.rejectSSL`

Whether to listen for and reject all HTTPS connections to this vhost. Useful in [default](nginx/virtualHosts.md#servicesnginxvirtualhostsnamedefault) server blocks to avoid serving the certificate for another vhost. Uses the `ssl_reject_handshake` directive available in nginx versions 1.19.4 and above.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.reuseport`

Create an individual listening socket . It is required to specify only once on one of the hosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.root`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.serverAliases`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.serverName`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.sslCertificate`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.sslCertificateKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.sslTrustedCertificate`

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.nginx.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.poolConfig`

Options for the Dolibarr PHP pool. See the documentation on [`php-fpm.conf`](https://www.php.net/manual/en/install.fpm.configuration.php) for details on configuration directives.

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

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.settings`

Dolibarr settings, see <https://github.com/Dolibarr/dolibarr/blob/develop/htdocs/conf/conf.php.example> for details.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.stateDir`

State and configuration directory dolibarr will use.

**Type:** `string`

**Default:**

```nix
"/var/lib/dolibarr"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)

## `services.dolibarr.user`

User account under which dolibarr runs.

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise you are responsible for ensuring the user exists before the dolibarr application starts.

**Type:** `string`

**Default:**

```nix
"dolibarr"
```

**Declared in:** [nixos/modules/services/web-apps/dolibarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dolibarr.nix)
