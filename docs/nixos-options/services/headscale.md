---
title: "services.headscale"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.headscale"
license: "MIT"
options: 56
---

# services.headscale

## `services.headscale.enable`

Whether to enable headscale, Open Source coordination server for Tailscale.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.package`

The headscale package to use.

**Type:** `package`

**Default:**

```nix
pkgs.headscale
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.address`

Listening address of headscale.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.configFile`

Path to the configuration file of headscale.

**Type:** `absolute path` (read only)

**Default:**

```nix
(pkgs.formats.yaml { }).generate "headscale.yaml" (lib.filterAttrsRecursive (n: v: v != null) config.services.headscale.settings)
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.group`

Group under which headscale runs.

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise you are responsible for ensuring the user exists before the headscale service starts.

**Type:** `string`

**Default:**

```nix
"headscale"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.port`

Listening port of headscale.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
443
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings`

Overrides to `config.yaml` as a Nix attribute set. Check the [example config](https://github.com/juanfont/headscale/blob/main/config-example.yaml) for possible options.

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.database.postgres.host`

Database host address.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.database.postgres.name`

Database name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"headscale"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.database.postgres.password_file`

A file containing the password corresponding to `database.user`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/headscale-dbpassword"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.database.postgres.port`

Database host port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
3306
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.database.postgres.user`

Database user.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"headscale"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.database.sqlite.path`

Path to the sqlite3 database file.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/headscale/db.sqlite"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.database.sqlite.write_ahead_log`

Enable WAL mode for SQLite. This is recommended for production environments. <https://www.sqlite.org/wal.html>

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.database.type`

Database engine to use. Please note that using Postgres is highly discouraged as it is only supported for legacy reasons. All new development, testing and optimisations are done with SQLite in mind.

**Type:** `one of "sqlite", "sqlite3", "postgres"`

**Default:**

```nix
"sqlite"
```

**Example:**

```nix
"postgres"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.derp.auto_update_enabled`

Whether to automatically update DERP maps on a set frequency.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.derp.paths`

List of file paths containing DERP maps. See [How Tailscale works](https://tailscale.com/blog/how-tailscale-works/) for more information on DERP maps.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.derp.server.private_key_path`

Path to derp private key file, generated automatically if it does not exist.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/headscale/derp_server_private.key"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.derp.update_frequency`

Frequency to update DERP maps.

**Type:** `string`

**Default:**

```nix
"24h"
```

**Example:**

```nix
"5m"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.derp.urls`

List of urls containing DERP maps. See [How Tailscale works](https://tailscale.com/blog/how-tailscale-works/) for more information on DERP maps.

**Type:** `list of string`

**Default:**

```nix
[
  "https://controlplane.tailscale.com/derpmap/default"
]
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.base_domain`

Defines the base domain to create the hostnames for MagicDNS. This domain must be different from the `server_url` domain. `base_domain` must be a FQDN, without the trailing dot. The FQDN of the hosts will be `hostname.base_domain` (e.g. `myhost.tailnet.example.com`).

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"tailnet.example.com"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.extra_records`

Extra DNS records to expose to clients.

**Type:** `null or (list of (submodule))`

**Default:**

```nix
null
```

**Example:**

```nix
''
  [ {
    name = "grafana.tailnet.example.com";
    type = "A";
    example = "100.64.0.3";
  } ]
''
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.extra_records.*.name`

DNS record name.

**Type:** `string`

**Example:**

```nix
"grafana.tailnet.example.com"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.extra_records.*.type`

DNS record type.

**Type:** `one of "A", "AAAA"`

**Example:**

```nix
"A"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.extra_records.*.value`

DNS record value (IP address).

**Type:** `string`

**Example:**

```nix
"100.64.0.3"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.extra_records_path`

Path to a JSON file containing extra DNS records. This is mutually exclusive with `extra_records`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/headscale/records.json"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.magic_dns`

Whether to use [MagicDNS](https://tailscale.com/kb/1081/magicdns/).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.nameservers.global`

List of nameservers to pass to Tailscale clients.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.nameservers.split`

Split DNS configuration (map of domains and which DNS server to use for each). See <https://tailscale.com/kb/1054/dns/>.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "foo.bar.com" = [
    "1.1.1.1"
  ];
}
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.override_local_dns`

Whether to [override clients' DNS servers](https://tailscale.com/kb/1054/dns#override-dns-servers).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.dns.search_domains`

Search domains to inject to Tailscale clients.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "mydomain.internal"
]
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.log.format`

headscale log format.

**Type:** `string`

**Default:**

```nix
"text"
```

**Example:**

```nix
"json"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.log.level`

headscale log level.

**Type:** `string`

**Default:**

```nix
"info"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.node.ephemeral.inactivity_timeout`

Time before an inactive ephemeral node is deleted.

**Type:** `string`

**Default:**

```nix
"30m"
```

**Example:**

```nix
"5m"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.noise.private_key_path`

Path to noise private key file, generated automatically if it does not exist.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/headscale/noise_private.key"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.allowed_domains`

Allowed principal domains. if an authenticated user's domain is not in this list authentication request will be rejected.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "example.com"
]
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.allowed_users`

Users allowed to authenticate even if not in allowedDomains.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "alice@example.com"
]
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.client_id`

OpenID Connect client ID.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.client_secret_path`

Path to OpenID Connect client secret file. Expands environment variables in format \${VAR}.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.extra_params`

Custom query parameters to send with the Authorize Endpoint request.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  domain_hint = "example.com";
}
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.issuer`

URL to OpenID issuer.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://openid.example.com"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.pkce.enabled`

Enable or disable PKCE (Proof Key for Code Exchange) support. PKCE adds an additional layer of security to the OAuth 2.0 authorization code flow by preventing authorization code interception attacks See https://datatracker.ietf.org/doc/html/rfc7636

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.pkce.method`

PKCE method to use:

- plain: Use plain code verifier
- S256: Use SHA256 hashed code verifier (default, recommended)

**Type:** `string`

**Default:**

```nix
"S256"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.oidc.scope`

Scopes used in the OIDC flow.

**Type:** `list of string`

**Default:**

```nix
[
  "openid"
  "profile"
  "email"
]
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.policy.mode`

The mode can be "file" or "database" that defines where the ACL policies are stored and read from.

**Type:** `one of "file", "database"`

**Default:**

```nix
"file"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.policy.path`

If the mode is set to "file", the path to a HuJSON file containing ACL policies.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.prefixes.allocation`

Strategy used for allocation of IPs to nodes, available options:

- sequential (default): assigns the next free IP from the previous given IP.
- random: assigns the next free IP from a pseudo-random IP generator (crypto/rand).

**Type:** `one of "sequential", "random"`

**Default:**

```nix
"sequential"
```

**Example:**

```nix
"random"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.prefixes.v4`

Each prefix consists of either an IPv4 or IPv6 address, and the associated prefix length, delimited by a slash. It must be within IP ranges supported by the Tailscale client - i.e., subnets of 100.64.0.0/10 and fd7a:115c:a1e0::/48.

**Type:** `string`

**Default:**

```nix
"100.64.0.0/10"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.prefixes.v6`

Each prefix consists of either an IPv4 or IPv6 address, and the associated prefix length, delimited by a slash. It must be within IP ranges supported by the Tailscale client - i.e., subnets of 100.64.0.0/10 and fd7a:115c:a1e0::/48.

**Type:** `string`

**Default:**

```nix
"fd7a:115c:a1e0::/48"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.server_url`

The url clients will connect to.

**Type:** `string`

**Default:**

```nix
"http://127.0.0.1:8080"
```

**Example:**

```nix
"https://myheadscale.example.com:443"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.tls_cert_path`

Path to already created certificate.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.tls_key_path`

Path to key for already created certificate.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.tls_letsencrypt_challenge_type`

Type of ACME challenge to use, currently supported types: `HTTP-01` or `TLS-ALPN-01`.

**Type:** `one of "TLS-ALPN-01", "HTTP-01"`

**Default:**

```nix
"HTTP-01"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.tls_letsencrypt_hostname`

Domain name to request a TLS certificate for.

**Type:** `null or string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.settings.tls_letsencrypt_listen`

When HTTP-01 challenge is chosen, letsencrypt must set up a verification endpoint, and it will be listening on: `:http = port 80`.

**Type:** `null or string`

**Default:**

```nix
":http"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)

## `services.headscale.user`

User account under which headscale runs.

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise you are responsible for ensuring the user exists before the headscale service starts.

**Type:** `string`

**Default:**

```nix
"headscale"
```

**Declared in:** [nixos/modules/services/networking/headscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/headscale.nix)
