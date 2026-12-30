---
title: "services.agorakit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.agorakit"
license: "MIT"
options: 76
---

# services.agorakit

## `services.agorakit.enable`

Whether to enable agorakit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.appKeyFile`

A file containing the Laravel APP_KEY - a 32 character long, base64 encoded key used for encryption where needed. Can be generated with \<code>head -c 32 /dev/urandom \| base64\</code>.

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/agorakit-appkey"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.appURL`

The root URL that you want to host agorakit on. All URLs in agorakit will be generated using this value. If you change this in the future you may need to run a command to update stored URLs in the database. Command example: \<code>php artisan agorakit:update-url https://old.example.com https://new.example.com\</code>

**Type:** `string`

**Default:**

```nix
"http\${lib.optionalString tlsEnabled \"s\"}://\${cfg.hostName}"
```

**Example:**

```nix
"https://example.com"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.config`

Agorakit configuration options to set in the \<filename>.env\</filename> file.

Refer to <https://github.com/agorakit/agorakit> for details on supported values.

Settings containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting \<filename>.env\</filename> file, the `OIDC_CLIENT_SECRET` key will be set to the contents of the \<filename>/run/keys/oidc_secret\</filename> file.

**Type:** `attribute set of (null or boolean or signed integer or 16 bit unsigned integer; between 0 and 65535 (both inclusive) or absolute path or string or (submodule))`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    ALLOWED_IFRAME_HOSTS = "https://example.com";
    AUTH_METHOD = "oidc";
    OIDC_NAME = "MyLogin";
    OIDC_DISPLAY_NAME_CLAIMS = "name";
    OIDC_CLIENT_ID = "agorakit";
    OIDC_CLIENT_SECRET = {_secret = "/run/keys/oidc_secret"};
    OIDC_ISSUER = "https://keycloak.example.com/auth/realms/My%20Realm";
    OIDC_ISSUER_DISCOVER = true;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.dataDir`

agorakit data directory

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/agorakit"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"agorakit"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.database.passwordFile`

A file containing the password corresponding to \<option>database.user\</option>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/agorakit-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.database.user`

Database username.

**Type:** `string`

**Default:**

```nix
user
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.group`

Group agorakit runs as.

**Type:** `string`

**Default:**

```nix
"agorakit"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.hostName`

The hostname to serve agorakit on.

**Type:** `string`

**Default:**

```nix
config.networking.fqdn
```

**Example:**

```nix
"agorakit.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.mail.driver`

Mail driver to use.

**Type:** `one of "smtp", "sendmail"`

**Default:**

```nix
"smtp"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.mail.encryption`

SMTP encryption mechanism to use.

**Type:** `null or value "tls" (singular enum)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.mail.from`

Mail "from" email.

**Type:** `string`

**Default:**

```nix
"mail@agorakit.com"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.mail.fromName`

Mail "from" name.

**Type:** `string`

**Default:**

```nix
"agorakit"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.mail.host`

Mail host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.mail.passwordFile`

A file containing the password corresponding to \<option>mail.user\</option>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/agorakit-mailpassword"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.mail.port`

Mail host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1025
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.mail.user`

Mail username.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"agorakit"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.maxUploadSize`

The maximum size for uploads (e.g. images).

**Type:** `string`

**Default:**

```nix
"18M"
```

**Example:**

```nix
"1G"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx`

With this option, you can customize the nginx virtualHost settings.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    serverAliases = [
      "agorakit.''${config.networking.domain}"
    ];
    # To enable encryption and let let's encrypt take care of certificate
    forceSSL = true;
    enableACME = true;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.acmeFallbackHost`

Host which to proxy requests to if ACME challenge is not found. Useful if you want multiple hosts to be able to verify the same domain name.

With this option, you could request certificates for the present domain with an ACME client that is running on another host, which you would specify here.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.acmeRoot`

Directory for the ACME challenge, which is **public**. Don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.basicAuth`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.default`

Makes this vhost the default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.extraConfig`

These lines go to the end of the vhost verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.forceSSL`

Whether to add a separate nginx server block that redirects (defaults to 301, configurable with `redirectCode`) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.globalRedirect`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.http2`

Whether to enable the HTTP/2 protocol. Note that (as of writing) due to nginx's implementation, to disable HTTP/2 you have to disable it on all vhosts that use a given IP address / port. If there is one server block configured to enable http2, then it is enabled for all server blocks on this IP. See <https://stackoverflow.com/a/39466948/263061>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.http3`

Whether to enable the HTTP/3 protocol. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that HTTP/3 support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/> HTTP/3 availability must be manually advertised, preferably in each location block.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.http3_hq`

Whether to enable the HTTP/0.9 protocol negotiation used in QUIC interoperability tests. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that special application protocol support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.kTLS`

Whether to enable kTLS support. Implementing TLS in the kernel (kTLS) improves performance by significantly reducing the need for copying operations between user space and the kernel. Required Nginx version 1.21.4 or later.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.listen`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.listen.*.addr`

Listen address.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.listen.*.extraParameters`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.listen.*.port`

Port number to listen on. If unset and the listen address is not a socket then nginx defaults to 80.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.listen.*.proxyProtocol`

Enable PROXY protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.listen.*.ssl`

Enable SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.listenAddresses`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.alias`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.basicAuth`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.fastcgiParams`

FastCGI parameters to override. Unlike in the Nginx configuration file, overriding only some default parameters won't unset the default values for other parameters.

**Type:** `attribute set of (string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.index`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.proxyPass`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.proxyWebsockets`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.recommendedProxySettings`

Enable recommended proxy settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedProxySettings
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.recommendedUwsgiSettings`

Enable recommended uwsgi settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedUwsgiSettings
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.return`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.root`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.tryFiles`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.useGrpcErrorPages`

Whether to configure error codes to be emitted as gRPC-compatible errors.

Should be set when proxying gRPC, and returning responses from nginx (like when adding authentication).

This defines a few `@grpc-*` locations inside the containing vhost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.locations.<name>.uwsgiPass`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.quic`

Whether to enable the QUIC transport protocol. Note that QUIC support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.redirectCode`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.rejectSSL`

Whether to listen for and reject all HTTPS connections to this vhost. Useful in [default](nginx/virtualHosts.md#servicesnginxvirtualhostsnamedefault) server blocks to avoid serving the certificate for another vhost. Uses the `ssl_reject_handshake` directive available in nginx versions 1.19.4 and above.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.reuseport`

Create an individual listening socket . It is required to specify only once on one of the hosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.root`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.serverAliases`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.serverName`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.sslCertificate`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.sslCertificateKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.sslTrustedCertificate`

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.nginx.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.phpPackage`

The php package to use.

**Type:** `package`

**Default:**

```nix
pkgs.php
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.poolConfig`

Options for the agorakit PHP pool. See the documentation on \<literal>php-fpm.conf\</literal> for details on configuration directives.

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

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)

## `services.agorakit.user`

User agorakit runs as.

**Type:** `string`

**Default:**

```nix
"agorakit"
```

**Declared in:** [nixos/modules/services/web-apps/agorakit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/agorakit.nix)
