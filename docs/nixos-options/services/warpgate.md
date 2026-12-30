---
title: "services.warpgate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.warpgate"
license: "MIT"
options: 77
---

# services.warpgate

## `services.warpgate.enable`

Whether to enable Warpgate. This module will initialize Warpgate base on your config automatically. Please run `warpgate recover-access` to gain access.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.package`

The warpgate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.warpgate
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.databaseEncryptionKeysFile`

Path to file containing encryption key(s) to encrypt target credentials stored in database. Should be a env-like file: `WARPGATE_ENCRYPTION_KEY=$(openssl rand -base64 32)`. If you are rotating key, move the old key to `WARPGATE_ENCRYPTION_KEY_OLD`. See [Encrypting credentials at rest](https://warpgate.null.page/encryption/).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.databaseUrlFile`

Path to file containing database connection string with credentials. Should be a one line file with: `database_url: <protocol>://<username>:<password>@<host>/<database>`. See [SeaORM documentation](https://www.sea-ql.org/SeaORM/docs/install-and-config/connection/).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings`

Warpgate configuration.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  http = {
    listen = "[::]:8011";
  };
  ssh = {
    enable = true;
    listen = "[::]:2211";
  };
}
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.database_url`

Database connection string. See [SeaORM documentation](https://www.sea-ql.org/SeaORM/docs/install-and-config/connection/).

**Type:** `null or string`

**Default:**

```nix
"sqlite:/var/lib/warpgate/db"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.external_host`

Configure the domain name of this Warpgate instance. See [HTTP domain binding](https://warpgate.null.page/http-domain-binding/). This option is considered legacy, please use protocol specific `external_host` instead.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.certificate`

Path to HTTPS listener certificate.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.certificate.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.cookie_max_age`

How long until logged in cookie expires.

**Type:** `string`

**Default:**

```nix
"1day"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.external_host`

The HTTP listener is reachable via this domain name externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.external_port`

The HTTP listener is reachable via this port externally.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.key`

Path to HTTPS listener private key.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.key.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.listen`

Listen endpoint of HTTP listener.

**Type:** `string`

**Default:**

```nix
"[::]:8888"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.proxy_protocol`

Accept HAProxy PROXY protocol v1/v2 headers from upstream reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.session_max_age`

How long until a logged in session expires.

**Type:** `string`

**Default:**

```nix
"30m"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.sni_certificates`

Certificates for additional domains.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    certificate = "/var/lib/warpgate/example.tld.pem";
    key = "/var/lib/warpgate/example.tld.key.pem";
  }
  {
    ...
  }
]
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.sni_certificates.*.certificate`

Path to certificate.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.sni_certificates.*.key`

Path to private key.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.http.trust_x_forwarded_headers`

Trust X-Forwarded-\* headers. Required when being reverse proxied. See [Running behind a reverse proxy](https://warpgate.null.page/reverse-proxy/).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.kubernetes.enable`

Whether to enable Kubernetes listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.kubernetes.certificate`

Path to Kubernetes listener certificate.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.certificate.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.kubernetes.external_host`

The Kubernetes listener is reachable via this domain name externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.kubernetes.external_port`

The Kubernetes listener is reachable via this port externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.kubernetes.key`

Path to Kubernetes listener private key.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.key.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.kubernetes.listen`

Listen endpoint of Kubernetes listener.

**Type:** `string`

**Default:**

```nix
"[::]:8443"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.kubernetes.proxy_protocol`

Accept HAProxy PROXY protocol v1/v2 headers from upstream reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.kubernetes.session_max_age`

How long until a logged in session expires.

**Type:** `string`

**Default:**

```nix
"30m"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.log.audit_retention`

How long Warpgate keeps its audit logs.

**Type:** `string`

**Default:**

```nix
"1year"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.log.format`

The format Warpgate emits logs in.

**Type:** `one of "text", "json"`

**Default:**

```nix
"text"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.log.retention`

How long Warpgate keeps its non-audit logs and session recordings.

**Type:** `string`

**Default:**

```nix
"7days"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.log.send_to`

Path of UNIX socket of log forwarder. See [Log forwarding](https://warpgate.null.page/log-forwarding/);

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.mysql.enable`

Whether to enable MySQL listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.mysql.advertised_version`

The server version advertised to clients during the handshake. Warpgate can't auto-match the target's version since the target is only known after the handshake, but Warpgate's clients use it to pick a protocol dialect.

**Type:** `string`

**Default:**

```nix
"8.0.3-Warpgate"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.mysql.certificate`

Path to MySQL listener certificate.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.certificate.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.mysql.external_host`

The MySQL listener is reachable via this domain name externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.mysql.external_port`

The MySQL listener is reachable via this port externally.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.mysql.key`

Path to MySQL listener private key.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.key.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.mysql.listen`

Listen endpoint of MySQL listener.

**Type:** `string`

**Default:**

```nix
"[::]:33306"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.mysql.proxy_protocol`

Accept HAProxy PROXY protocol v1/v2 headers from upstream reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.postgres.enable`

Whether to enable PostgreSQL listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.postgres.certificate`

Path to PostgreSQL listener certificate.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.certificate.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.postgres.external_host`

The PostgreSQL listener is reachable via this domain name externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.postgres.external_port`

The PostgreSQL listener is reachable via this port externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.postgres.key`

Path to PostgreSQL listener private key.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.key.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.postgres.listen`

Listen endpoint of PostgreSQL listener.

**Type:** `string`

**Default:**

```nix
"[::]:55432"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.postgres.proxy_protocol`

Accept HAProxy PROXY protocol v1/v2 headers from upstream reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.rdp.enable`

Whether to enable RDP listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.rdp.certificate`

Path to RDP listener certificate.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.certificate.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.rdp.external_host`

The RDP listener is reachable via this domain name externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.rdp.external_port`

The RDP listener is reachable via this port externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.rdp.key`

Path to RDP listener private key.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.key.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.rdp.listen`

Listen endpoint of RDP listener.

**Type:** `string`

**Default:**

```nix
"[::]:3389"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.rdp.proxy_protocol`

Accept HAProxy PROXY protocol v1/v2 headers from the listener's peer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.enable`

Whether to enable SSH listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.external_host`

The SSH listener is reachable via this domain name externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.external_port`

The SSH listener is reachable via this port externally.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.host_key_verification`

Specify host key verification action when connecting to a SSH target with unknown/differing host key.

**Type:** `one of "prompt", "auto_accept", "auto_reject"`

**Default:**

```nix
"prompt"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.inactivity_timeout`

How long can user be inactive until Warpgate terminates the connection.

**Type:** `string`

**Default:**

```nix
"5m"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.keepalive_interval`

If nothing is received from the client for this amount of time, server will send a keepalive message.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.keys`

Path to store SSH host & client keys.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/ssh-keys"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.listen`

Listen endpoint of SSH listener.

**Type:** `string`

**Default:**

```nix
"[::]:2222"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.ssh.proxy_protocol`

Accept HAProxy PROXY protocol v1/v2 headers from upstream reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.sso_providers`

Configure OIDC single sign-on providers. Main documentation can be found [here](https://warpgate.null.page/sso).

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "3rd party SSO";
    label = "ACME SSO";
    provider = {
      type = "custom";
      client_id = "123...";
      client_secret = "BC...";
      issuer_url = "https://sso.acme.inc";
      scopes = ["email"];
    };
  }
  {
    ...
  }
]
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.sso_providers.*.auto_create_users`

Whether to create user automatically at first SSO login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.sso_providers.*.label`

SSO provider name displayed on login page.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.sso_providers.*.name`

Internal identifier of SSO provider.

**Type:** `string`

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.sso_providers.*.provider`

SSO provider configurations. See [here](https://github.com/warp-tech/warpgate/blob/ffc755f0137944bd39cf4cbce90f4279da500943/config-schema.json#L430) for all acceptable options.

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.sso_providers.*.return_domain_whitelist`

Controls the SSO return URL supplied to SSO provider. This will also required you to connect to this instance via whitelisted domain when doing SSO login.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.sso_providers.*.return_url_prefix`

Controls the SSO return URL supplied to SSO provider. Useful for providers that do not allow the @ sign in the URL (e.g. Azure).

**Type:** `one of "@", "_"`

**Default:**

```nix
"@"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.vnc.enable`

Whether to enable VNC listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.vnc.enable_ard_auth`

Enable Apple-DH (Apple Remote Desktop / type 30) auth, which is to ensure compatibility with Apple clients. However [connections from macOS built-in VNC client with ARD auth is not supported](https://github.com/warp-tech/warpgate/blob/47e676969a0b1e0b8456f9a5f1474d6c58648c4f/warpgate-protocol-vnc/src/server/rfb.rs#L8-L10).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.vnc.certificate`

Path to VNC listener certificate.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.certificate.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.vnc.external_host`

The VNC listener is reachable via this domain name externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.vnc.external_port`

The VNC listener is reachable via this port externally.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.vnc.key`

Path to VNC listener private key.

**Type:** `string`

**Default:**

```nix
"/var/lib/warpgate/tls.key.pem"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.vnc.listen`

Listen endpoint of VNC listener.

**Type:** `string`

**Default:**

```nix
"[::]:5900"
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)

## `services.warpgate.settings.vnc.proxy_protocol`

Accept HAProxy PROXY protocol v1/v2 headers from the listener's peer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/warpgate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/warpgate.nix)
