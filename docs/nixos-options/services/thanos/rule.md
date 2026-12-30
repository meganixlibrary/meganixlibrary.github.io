---
title: "services.thanos.rule"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.thanos.rule"
license: "MIT"
options: 30
part_of: "services/thanos.md"
---

# services.thanos.rule

## `services.thanos.rule.enable`

Whether to enable the Thanos ruler service which evaluates Prometheus rules against given Query nodes, exposing Store API and storing old blocks in bucket.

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

## `services.thanos.rule.alert.label-drop`

Labels by name to drop before sending to alertmanager.

This allows alert to be deduplicated on replica label.

Similar Prometheus alert relabelling

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.alert.query-url`

The external Thanos Query URL that would be set in all alerts 'Source' field.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.alertmanagers.send-timeout`

Timeout for sending alerts to alertmanager.

Defaults to `10s` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.alertmanagers.urls`

Alertmanager replica URLs to push firing alerts.

Ruler claims success if push to at least one alertmanager from discovered succeeds. The scheme may be prefixed with `dns+` or `dnssrv+` to detect Alertmanager IPs through respective DNS lookups. The port defaults to `9093` or the SRV record's value. The URL path is used as a prefix for the regular Alertmanager API path.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.arguments`

Arguments to the `thanos rule` command.

Defaults to a list of arguments formed by converting the structured options of `services.thanos.rule` to a list of arguments.

Overriding this option will cause none of the structured options to have any effect. So only set this if you know what you're doing!

**Type:** `list of string`

**Default:**

calculated from `config.services.thanos.rule`

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.eval-interval`

The default evaluation interval to use.

Defaults to `1m` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.grpc-address`

Listen `ip:port` address for gRPC endpoints (StoreAPI).

Make sure this address is routable from other components.

Defaults to `0.0.0.0:10901` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.grpc-server-tls-cert`

TLS Certificate for gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.grpc-server-tls-client-ca`

TLS CA to verify clients against.

If no client CA is specified, there is no client verification on server side. (tls.NoClientCert)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.grpc-server-tls-key`

TLS Key for the gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.http-address`

Listen `host:port` for HTTP endpoints.

Defaults to `0.0.0.0:10902` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.labels`

Labels to be applied to all generated metrics.

Similar to external labels for Prometheus, used to identify ruler and its blocks as unique source.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.log.format`

Log format to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.log.level`

Log filtering level.

Defaults to `info` in Thanos when set to `null`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.objstore.config`

Object store configuration.

When not `null` the attribute set gets converted to a YAML file and stored in the Nix store. The option `objstore.config-file` will default to its path.

If `objstore.config-file` is set this option has no effect.

See format details: <https://thanos.io/tip/thanos/storage.md/#configuring-access-to-object-storage>

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.objstore.config-file`

Path to YAML file that contains object store configuration.

See format details: <https://thanos.io/tip/thanos/storage.md/#configuring-access-to-object-storage>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.objstore.config == null then null
else toString (format.generate "objstore.yaml" config.services.thanos.<cmd>.objstore.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.query.addresses`

Addresses of statically configured query API servers.

The scheme may be prefixed with `dns+` or `dnssrv+` to detect query API servers through respective DNS lookups.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.query.sd-dns-interval`

Interval between DNS resolutions.

Defaults to `30s` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.query.sd-files`

Path to file that contain addresses of query peers. The path can be a glob pattern.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.query.sd-interval`

Refresh interval to re-read file SD files. (used as a fallback)

Defaults to `5m` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.rule-files`

Rule files that should be used by rule manager. Can be in glob format.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.stateDir`

Data directory relative to `/var/lib`.

**Type:** `string`

**Default:**

```nix
"thanos-rule"
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.tracing.config`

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

## `services.thanos.rule.tracing.config-file`

Path to YAML file that contains tracing configuration.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.tracing.config == null then null
else toString (format.generate "tracing.yaml" config.services.thanos.<cmd>.tracing.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.tsdb.block-duration`

Block duration for TSDB block.

Defaults to `2h` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.tsdb.retention`

Block retention time on local disk.

Defaults to `48h` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.web.external-prefix`

Static prefix for all HTML links and redirect URLs in the UI query web interface.

Actual endpoints are still served on / or the `web.route-prefix`. This allows thanos UI to be served behind a reverse proxy that strips a URL sub-path.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.web.prefix-header`

Name of HTTP request header used for dynamic prefixing of UI links and redirects.

This option is ignored if the option `web.external-prefix` is set.

Security risk: enable this option only if a reverse proxy in front of thanos is resetting the header.

The header `X-Forwarded-Prefix` can be useful, for example, if Thanos UI is served via Traefik reverse proxy with `PathPrefixStrip` option enabled, which sends the stripped prefix value in `X-Forwarded-Prefix` header. This allows thanos UI to be served on a sub-path.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.rule.web.route-prefix`

Prefix for API and UI endpoints.

This allows thanos UI to be served on a sub-path.

This option is analogous to `--web.route-prefix` of Promethus.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)
