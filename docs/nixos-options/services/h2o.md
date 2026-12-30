---
title: "services.h2o"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.h2o"
license: "MIT"
options: 29
---

# services.h2o

## `services.h2o.enable`

Whether to enable H2O web server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.package`

The h2o package to use.

**Type:** `package`

**Default:**

```nix
pkgs.h2o
```

**Example:**

```nix
pkgs.h2o.override {
  withMruby = false;
  openssl = pkgs.openssl_legacy;
}
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.defaultHTTPListenPort`

If hosts do not specify listen.port, use these ports for HTTP by default.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
80
```

**Example:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.defaultTLSListenPort`

If hosts do not specify listen.port, use these ports for SSL by default.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Example:**

```nix
8443
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.defaultTLSRecommendations`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.group`

Group running H2O services

**Type:** `non-empty string`

**Default:**

```nix
"h2o"
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts`

The `hosts` config to be merged with the settings.

Note that unlike YAML used for H2O, Nix will not support duplicate keys to, for instance, have multiple listens in a host block; use the virtual host options in like `http` & `tls` or use `$HOST:$PORT` keys if manually specifying config.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "hydra.example.com" = {
    tls = {
      policy = "force";
      identity = [
        {
          key-file = "/path/to/key";
          certificate-file = "/path/to/cert";
        };
      ];
      extraSettings = {
        minimum-version = "TLSv1.3";
      };
    };
    settings = {
      paths."/" = {
        "file:dir" = "/var/www/default";
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.acme`

ACME options for virtual host.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.acme.enable`

Whether to ask Let’s Encrypt to sign a certificate for this virtual host. Alternatively, an existing host can be used thru `acme.useHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.acme.root`

Directory for the ACME challenge, which is **public**. Don’t put certs or keys in here. Set to `null` to inherit from config.security.acme.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.acme.useHost`

An existing Let’s Encrypt certificate to use for this virtual host. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `acme.enable`. Note that this option neither creates any certificates nor does it add subdomains to existing ones — you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.host`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.http`

HTTP options for virtual host

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.http.port`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.serverAliases`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.serverName`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.settings`

Attrset to be transformed into YAML for host config. Note that the HTTP / TLS configurations will override these config values. See <https://h2o.examp1e.net/configure/base_directives.html#hosts>.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls`

TLS options for virtual host

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.extraSettings`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.identity`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.identity.*.certificate-file`

Path to certificate file. See <https://h2o.examp1e.net/configure/base_directives.html#certificate-file>.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.identity.*.key-file`

Path to key file. See <https://h2o.examp1e.net/configure/base_directives.html#key-file>.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.policy`

`add` will additionally listen for TLS connections. `only` will disable TLS connections. `force` will redirect non-TLS traffic to the TLS connection.

**Type:** `one of "add", "only", "force"`

**Example:**

```nix
"force"
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.port`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.quic`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.recommendations`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.hosts.<name>.tls.redirectCode`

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

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.settings`

Configuration for H2O (see <https://h2o.examp1e.net/configure.html>)

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  compress = "ON";
  ssl-offload = "kernel";
  http2-reprioritize-blocking-assets = "ON";
  "file.mime.addtypes" = {
    "text/x-rst" = {
      extensions = [ ".rst" ];
      is_compressible = "YES";
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)

## `services.h2o.user`

User running H2O service

**Type:** `non-empty string`

**Default:**

```nix
"h2o"
```

**Declared in:** [nixos/modules/services/web-servers/h2o/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/h2o/default.nix)
