---
title: "services.thanos"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.thanos"
license: "MIT"
options: 97
---

# services.thanos

**Parts of this page:**

- [services.thanos.query](thanos/query.md): 33 options
- [services.thanos.rule](thanos/rule.md): 30 options

## `services.thanos.package`

The thanos package to use.

**Type:** `package`

**Default:**

```nix
pkgs.thanos
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.enable`

Whether to enable the Thanos compactor which continuously compacts blocks in an object store bucket.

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

## `services.thanos.compact.arguments`

Arguments to the `thanos compact` command.

Defaults to a list of arguments formed by converting the structured options of `services.thanos.compact` to a list of arguments.

Overriding this option will cause none of the structured options to have any effect. So only set this if you know what you're doing!

**Type:** `list of string`

**Default:**

calculated from `config.services.thanos.compact`

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.compact.concurrency`

Number of goroutines to use when compacting groups.

Defaults to `1` in Thanos when set to `null`.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.consistency-delay`

Minimum age of fresh (non-compacted) blocks before they are being processed. Malformed blocks older than the maximum of consistency-delay and 30m0s will be removed.

Defaults to `30m` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.downsampling.disable`

Disables downsampling.

This is not recommended as querying long time ranges without non-downsampled data is not efficient and useful e.g it is not possible to render all samples for a human eye anyway

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.http-address`

Listen `host:port` for HTTP endpoints.

Defaults to `0.0.0.0:10902` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.log.format`

Log format to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.log.level`

Log filtering level.

Defaults to `info` in Thanos when set to `null`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.objstore.config`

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

## `services.thanos.compact.objstore.config-file`

Path to YAML file that contains object store configuration.

See format details: <https://thanos.io/tip/thanos/storage.md/#configuring-access-to-object-storage>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.objstore.config == null then null
else toString (format.generate "objstore.yaml" config.services.thanos.<cmd>.objstore.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.retention.resolution-1h`

How long to retain samples of resolution 2 (1 hour) in bucket.

`0d` - disables this retention

Defaults to `0d` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.retention.resolution-5m`

How long to retain samples of resolution 1 (5 minutes) in bucket.

`0d` - disables this retention

Defaults to `0d` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.retention.resolution-raw`

How long to retain raw samples in bucket.

`0d` - disables this retention

Defaults to `0d` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.startAt`

When this option is set to a `systemd.time` specification the Thanos compactor will run at the specified period.

When this option is `null` the Thanos compactor service will run continuously. So it will not exit after all compactions have been processed but wait for new work.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.stateDir`

Data directory relative to `/var/lib` in which to cache blocks and process compactions.

**Type:** `string`

**Default:**

```nix
"thanos-compact"
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.compact.tracing.config`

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

## `services.thanos.compact.tracing.config-file`

Path to YAML file that contains tracing configuration.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.tracing.config == null then null
else toString (format.generate "tracing.yaml" config.services.thanos.<cmd>.tracing.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.downsample.enable`

Whether to enable the Thanos downsampler which continuously downsamples blocks in an object store bucket.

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

## `services.thanos.downsample.arguments`

Arguments to the `thanos downsample` command.

Defaults to a list of arguments formed by converting the structured options of `services.thanos.downsample` to a list of arguments.

Overriding this option will cause none of the structured options to have any effect. So only set this if you know what you're doing!

**Type:** `list of string`

**Default:**

calculated from `config.services.thanos.downsample`

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.downsample.log.format`

Log format to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.downsample.log.level`

Log filtering level.

Defaults to `info` in Thanos when set to `null`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.downsample.objstore.config`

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

## `services.thanos.downsample.objstore.config-file`

Path to YAML file that contains object store configuration.

See format details: <https://thanos.io/tip/thanos/storage.md/#configuring-access-to-object-storage>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.objstore.config == null then null
else toString (format.generate "objstore.yaml" config.services.thanos.<cmd>.objstore.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.downsample.stateDir`

Data directory relative to `/var/lib` in which to cache blocks and process downsamplings.

**Type:** `string`

**Default:**

```nix
"thanos-downsample"
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.downsample.tracing.config`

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

## `services.thanos.downsample.tracing.config-file`

Path to YAML file that contains tracing configuration.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.tracing.config == null then null
else toString (format.generate "tracing.yaml" config.services.thanos.<cmd>.tracing.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.enable`

Whether to enable the Thanos query frontend implements a service deployed in front of queriers to improve query parallelization and caching..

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

## `services.thanos.query-frontend.arguments`

Arguments to the `thanos query-frontend` command.

Defaults to a list of arguments formed by converting the structured options of `services.thanos.query-frontend` to a list of arguments.

Overriding this option will cause none of the structured options to have any effect. So only set this if you know what you're doing!

**Type:** `list of string`

**Default:**

calculated from `config.services.thanos.query-frontend`

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.grpc-address`

Listen `ip:port` address for gRPC endpoints (StoreAPI).

Make sure this address is routable from other components.

Defaults to `0.0.0.0:10901` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.grpc-server-tls-cert`

TLS Certificate for gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.grpc-server-tls-client-ca`

TLS CA to verify clients against.

If no client CA is specified, there is no client verification on server side. (tls.NoClientCert)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.grpc-server-tls-key`

TLS Key for the gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.http-address`

Listen `host:port` for HTTP endpoints.

Defaults to `0.0.0.0:10902` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.log.format`

Log format to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.log.level`

Log filtering level.

Defaults to `info` in Thanos when set to `null`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.query-frontend.downstream-url`

URL of downstream Prometheus Query compatible API.

Defaults to `http://localhost:9090` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.query-frontend.tracing.config`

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

## `services.thanos.query-frontend.tracing.config-file`

Path to YAML file that contains tracing configuration.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.tracing.config == null then null
else toString (format.generate "tracing.yaml" config.services.thanos.<cmd>.tracing.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.enable`

Whether to enable the Thanos receiver which accept Prometheus remote write API requests and write to local tsdb.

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

## `services.thanos.receive.arguments`

Arguments to the `thanos receive` command.

Defaults to a list of arguments formed by converting the structured options of `services.thanos.receive` to a list of arguments.

Overriding this option will cause none of the structured options to have any effect. So only set this if you know what you're doing!

**Type:** `list of string`

**Default:**

calculated from `config.services.thanos.receive`

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.grpc-address`

Listen `ip:port` address for gRPC endpoints (StoreAPI).

Make sure this address is routable from other components.

Defaults to `0.0.0.0:10901` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.grpc-server-tls-cert`

TLS Certificate for gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.grpc-server-tls-client-ca`

TLS CA to verify clients against.

If no client CA is specified, there is no client verification on server side. (tls.NoClientCert)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.grpc-server-tls-key`

TLS Key for the gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.http-address`

Listen `host:port` for HTTP endpoints.

Defaults to `0.0.0.0:10902` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.labels`

External labels to announce.

This flag will be removed in the future when handling multiple tsdb instances is added.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.log.format`

Log format to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.log.level`

Log filtering level.

Defaults to `info` in Thanos when set to `null`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.objstore.config`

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

## `services.thanos.receive.objstore.config-file`

Path to YAML file that contains object store configuration.

See format details: <https://thanos.io/tip/thanos/storage.md/#configuring-access-to-object-storage>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.objstore.config == null then null
else toString (format.generate "objstore.yaml" config.services.thanos.<cmd>.objstore.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.receive.grpc-compression`

Compression algorithm to use for gRPC requests to other receivers.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.remote-write.address`

Address to listen on for remote write requests.

Defaults to `0.0.0.0:19291` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.stateDir`

Data directory relative to `/var/lib` of TSDB.

**Type:** `string`

**Default:**

```nix
"thanos-receive"
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.tracing.config`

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

## `services.thanos.receive.tracing.config-file`

Path to YAML file that contains tracing configuration.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.tracing.config == null then null
else toString (format.generate "tracing.yaml" config.services.thanos.<cmd>.tracing.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.receive.tsdb.retention`

How long to retain raw samples on local storage.

`0d` - disables this retention

Defaults to `15d` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.enable`

Whether to enable the Thanos sidecar for Prometheus server.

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

## `services.thanos.sidecar.arguments`

Arguments to the `thanos sidecar` command.

Defaults to a list of arguments formed by converting the structured options of `services.thanos.sidecar` to a list of arguments.

Overriding this option will cause none of the structured options to have any effect. So only set this if you know what you're doing!

**Type:** `list of string`

**Default:**

calculated from `config.services.thanos.sidecar`

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.grpc-address`

Listen `ip:port` address for gRPC endpoints (StoreAPI).

Make sure this address is routable from other components.

Defaults to `0.0.0.0:10901` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.grpc-server-tls-cert`

TLS Certificate for gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.grpc-server-tls-client-ca`

TLS CA to verify clients against.

If no client CA is specified, there is no client verification on server side. (tls.NoClientCert)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.grpc-server-tls-key`

TLS Key for the gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.http-address`

Listen `host:port` for HTTP endpoints.

Defaults to `0.0.0.0:10902` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.log.format`

Log format to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.log.level`

Log filtering level.

Defaults to `info` in Thanos when set to `null`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.objstore.config`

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

## `services.thanos.sidecar.objstore.config-file`

Path to YAML file that contains object store configuration.

See format details: <https://thanos.io/tip/thanos/storage.md/#configuring-access-to-object-storage>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.objstore.config == null then null
else toString (format.generate "objstore.yaml" config.services.thanos.<cmd>.objstore.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.prometheus.url`

URL at which to reach Prometheus's API.

For better performance use local network.

Defaults to `http://localhost:9090` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.reloader.config-envsubst-file`

Output file for environment variable substituted config file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.reloader.config-file`

Config file watched by the reloader.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.reloader.rule-dirs`

Rule directories for the reloader to refresh.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.tracing.config`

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

## `services.thanos.sidecar.tracing.config-file`

Path to YAML file that contains tracing configuration.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.tracing.config == null then null
else toString (format.generate "tracing.yaml" config.services.thanos.<cmd>.tracing.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.sidecar.tsdb.path`

Data directory of TSDB.

**Type:** `string`

**Default:**

```nix
"/var/lib/${config.services.prometheus.stateDir}/data"
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.enable`

Whether to enable the Thanos store node giving access to blocks in a bucket provider.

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

## `services.thanos.store.arguments`

Arguments to the `thanos store` command.

Defaults to a list of arguments formed by converting the structured options of `services.thanos.store` to a list of arguments.

Overriding this option will cause none of the structured options to have any effect. So only set this if you know what you're doing!

**Type:** `list of string`

**Default:**

calculated from `config.services.thanos.store`

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.block-sync-concurrency`

Number of goroutines to use when syncing blocks from object storage.

Defaults to `20` in Thanos when set to `null`.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.chunk-pool-size`

Maximum size of concurrently allocatable bytes for chunks.

Defaults to `2GB` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.grpc-address`

Listen `ip:port` address for gRPC endpoints (StoreAPI).

Make sure this address is routable from other components.

Defaults to `0.0.0.0:10901` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.grpc-server-tls-cert`

TLS Certificate for gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.grpc-server-tls-client-ca`

TLS CA to verify clients against.

If no client CA is specified, there is no client verification on server side. (tls.NoClientCert)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.grpc-server-tls-key`

TLS Key for the gRPC server, leave blank to disable TLS

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.http-address`

Listen `host:port` for HTTP endpoints.

Defaults to `0.0.0.0:10902` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.index-cache-size`

Maximum size of items held in the index cache.

Defaults to `250MB` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.log.format`

Log format to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.log.level`

Log filtering level.

Defaults to `info` in Thanos when set to `null`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.max-time`

End of time range limit to serve.

Thanos Store serves only blocks, which happened earlier than this value. Option can be a constant time in RFC3339 format or time duration relative to current time, such as -1d or 2h45m. Valid duration units are ms, s, m, h, d, w, y.

Defaults to `9999-12-31T23:59:59Z` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.min-time`

Start of time range limit to serve.

Thanos Store serves only metrics, which happened later than this value. Option can be a constant time in RFC3339 format or time duration relative to current time, such as -1d or 2h45m. Valid duration units are ms, s, m, h, d, w, y.

Defaults to `0000-01-01T00:00:00Z` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.objstore.config`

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

## `services.thanos.store.objstore.config-file`

Path to YAML file that contains object store configuration.

See format details: <https://thanos.io/tip/thanos/storage.md/#configuring-access-to-object-storage>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.objstore.config == null then null
else toString (format.generate "objstore.yaml" config.services.thanos.<cmd>.objstore.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.stateDir`

Data directory relative to `/var/lib` in which to cache remote blocks.

**Type:** `string`

**Default:**

```nix
"thanos-store"
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.store.grpc.series-max-concurrency`

Maximum number of concurrent Series calls.

Defaults to `20` in Thanos when set to `null`.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.store.limits.request-samples`

The maximum samples allowed for a single Series request. The Series call fails if this limit is exceeded.

`0` means no limit.

NOTE: For efficiency the limit is internally implemented as 'chunks limit' considering each chunk contains a maximum of 120 samples.

Defaults to `0` in Thanos when set to `null`.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.sync-block-duration`

Repeat interval for syncing the blocks between local and remote view.

Defaults to `3m` in Thanos when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)

## `services.thanos.store.tracing.config`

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

## `services.thanos.store.tracing.config-file`

Path to YAML file that contains tracing configuration.

See format details: <https://thanos.io/tip/thanos/tracing.md/#configuration>

**Type:** `null or string`

**Default:**

```nix
if config.services.thanos.<cmd>.tracing.config == null then null
else toString (format.generate "tracing.yaml" config.services.thanos.<cmd>.tracing.config);
```

**Declared in:** [nixos/modules/services/monitoring/thanos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/thanos.nix)
