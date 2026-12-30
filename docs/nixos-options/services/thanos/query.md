---
title: "services.thanos.query"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.thanos.query"
license: "MIT"
options: 33
part_of: "services/thanos.md"
---

# services.thanos.query

## `services.thanos.query.enable`

Whether to enable the Thanos query node exposing PromQL enabled Query API with data retrieved from multiple store nodes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.arguments`

Arguments to the `thanos query` command.

Defaults to a list of arguments formed by converting the structured options of `services.thanos.query` to a list of arguments.

Overriding this option will cause none of the structured options to have any effect. So only set this if you know what you're doing!

**Type:** `list of string`

**Default:**

calculated from `config.services.thanos.query`

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.endpoints`

Addresses of statically configured Thanos API servers (repeatable).

The scheme may be prefixed with 'dns+' or 'dnssrv+' to detect Thanos API servers through respective DNS lookups.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-address`

Listen `ip:port` address for gRPC endpoints (StoreAPI).

Make sure this address is routable from other components.

Defaults to `0.0.0.0:10901` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-client-server-name`

Server name to verify the hostname on the returned gRPC certificates. See <https://tools.ietf.org/html/rfc4366#section-3.1>

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-client-tls-ca`

TLS CA Certificates to use to verify gRPC servers

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-client-tls-cert`

TLS Certificates to use to identify this client to the server

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-client-tls-key`

TLS Key for the client's certificate

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-client-tls-secure`

Use TLS when talking to the gRPC server

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-compression`

Compression algorithm to use for gRPC requests to other clients.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-server-tls-cert`

TLS Certificate for gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-server-tls-client-ca`

TLS CA to verify clients against.

If no client CA is specified, there is no client verification on server side. (tls.NoClientCert)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.grpc-server-tls-key`

TLS Key for the gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.http-address`

Listen `host:port` for HTTP endpoints.

Defaults to `0.0.0.0:10902` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.log.format`

Log format to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.log.level`

Log filtering level.

Defaults to `info` in Thanos when set to `null`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.query.auto-downsampling`

Enable automatic adjustment (step / 5) to what source of data should be used in store gateways if no `max_source_resolution` param is specified.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.query.default-evaluation-interval`

Set default evaluation interval for sub queries.

Defaults to `1m` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.query.max-concurrent`

Maximum number of queries processed concurrently by query node.

Defaults to `20` in Thanos when set to `null`.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.query.partial-response`

Enable partial response for queries if no `partial_response` param is specified.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.query.replica-labels`

Labels to treat as a replica indicator along which data is deduplicated.

Still you will be able to query without deduplication using 'dedup=false' parameter. Data includes time series, recording rules, and alerting rules.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.query.timeout`

Maximum time to process query by query node.

Defaults to `2m` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.selector-labels`

Query selector labels that will be exposed in info endpoint.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.store.response-timeout`

If a Store doesn't send any data in this specified duration then a Store will be ignored and partial data will be returned if it's enabled. `0` disables timeout.

Defaults to `0ms` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.store.sd-dns-interval`

Interval between DNS resolutions.

Defaults to `30s` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.store.sd-files`

Path to files that contain addresses of store API servers. The path can be a glob pattern.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.store.sd-interval`

Refresh interval to re-read file SD files. It is used as a resync fallback.

Defaults to `5m` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.store.unhealthy-timeout`

Timeout before an unhealthy store is cleaned from the store UI page.

Defaults to `5m` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.tracing.config`

Tracing configuration.

When not `null` the attribute set gets converted to a YAML file and stored in the Nix store. The option `tracing.config-file` will default to its path.

If `tracing.config-file` is set this option has no effect.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.tracing.config-file`

Path to YAML file that contains tracing configuration.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.tracing.config == null then null
else toString (format.generate "tracing.yaml" config.services.thanos.<cmd>.tracing.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.web.external-prefix`

Static prefix for all HTML links and redirect URLs in the UI query web interface.

Actual endpoints are still served on / or the `web.route-prefix`. This allows thanos UI to be served behind a reverse proxy that strips a URL sub-path.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.web.prefix-header`

Name of HTTP request header used for dynamic prefixing of UI links and redirects.

This option is ignored if the option `web.external-prefix` is set.

Security risk: enable this option only if a reverse proxy in front of thanos is resetting the header.

The setting `web.prefix-header="X-Forwarded-Prefix"` can be useful, for example, if Thanos UI is served via Traefik reverse proxy with `PathPrefixStrip` option enabled, which sends the stripped prefix value in `X-Forwarded-Prefix` header. This allows thanos UI to be served on a sub-path.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query.web.route-prefix`

Prefix for API and UI endpoints.

This allows thanos UI to be served on a sub-path. This option is analogous to `web.route-prefix` of Promethus.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)
