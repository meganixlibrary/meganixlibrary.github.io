---
title: "services.hydra"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hydra"
license: "MIT"
options: 101
---

# services.hydra

## `services.hydra.enable`

Whether to run Hydra services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.package`

The hydra package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hydra
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.enable`

Whether to enable hydra-ad-hoc, an experimental service presenting Hydra as one big Nix daemon. It serves the Nix daemon protocol on [`services.hydra.adHoc.socketPath`](#serviceshydraadhocsocketpath), and derivations realised through it are built by the queue runner as Hydra builds of a hidden `adhoc/adhoc` jobset.

Members of the `hydra-ad-hoc` group can use the socket. Until the daemon has its own access control, they are effectively trusted Nix users on this machine, so grant membership as carefully as [`nix.settings.trusted-users`](../nix.md#nixsettingstrusted-users).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.package`

The `hydra-ad-hoc` package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hydra-ad-hoc.override { withOtel = config.services.hydra.adHoc.otel.enable; }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.otel`

OpenTelemetry (OTLP) tracing options for hydra-ad-hoc.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.otel.enable`

Whether to enable OpenTelemetry tracing. This builds hydra-ad-hoc with the `otel` cargo feature and exports spans via OTLP/gRPC, configured through the standard `OTEL_*` environment variables .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.otel.endpoint`

OTLP collector endpoint (`OTEL_EXPORTER_OTLP_ENDPOINT`). The exporter uses gRPC, so point it at the gRPC port (typically 4317).

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://127.0.0.1:4317"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.otel.extraEnv`

Additional `OTEL_*` environment variables not exposed as dedicated options.

**Type:** `attribute set of (optionally newline-terminated) single-line string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  OTEL_TRACES_SAMPLER = "parentbased_traceidratio";
  OTEL_TRACES_SAMPLER_ARG = "0.1";
}
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.otel.headers`

Headers sent to the collector (`OTEL_EXPORTER_OTLP_HEADERS`). They end up in the world-readable systemd unit, so do not put secrets here.

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Example:**

```nix
"authorization=Bearer token"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.otel.protocol`

OTLP protocol (`OTEL_EXPORTER_OTLP_PROTOCOL`).

**Type:** `null or one of "grpc", "http/protobuf", "http/json"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.otel.serviceName`

Service name reported to the collector (`OTEL_SERVICE_NAME`). Defaults to the binary name (`hydra-ad-hoc`).

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.settings`

Settings for hydra-ad-hoc, written to `/etc/hydra/ad-hoc.toml`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.settings.dbUrl`

PostgreSQL database URL.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
config.services.hydra.dbUrl
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.settings.hydraDataDir`

Hydra data directory, whose build logs are streamed to clients.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/hydra"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.settings.maxDbConnections`

Maximum number of PostgreSQL connections.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.settings.storeDir`

Nix store directory.

**Type:** `absolute path`

**Default:**

```nix
builtins.storeDir
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.settings.upstreamSocket`

Upstream nix-daemon socket that read operations and `.drv` uploads are proxied to.

**Type:** `absolute path`

**Default:**

```nix
"/nix/var/nix/daemon-socket/socket"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.adHoc.socketPath`

Unix socket clients connect to, e.g. with `nix-store --store unix:///run/hydra-ad-hoc/socket --realise ...`.

**Type:** `absolute path`

**Default:**

```nix
"/run/hydra-ad-hoc/socket"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.dbUrl`

`postgres://` URL of the Hydra database.

An `application_name` query parameter is appended per service (e.g. `hydra-evaluator`), so do not set one here.

**Type:** `string`

**Default:**

```nix
"postgres://hydra@%2Frun%2Fpostgresql:5432/hydra"
```

**Example:**

```nix
"postgres://foo@postgres.example.org:5432/hydra"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.debugServer`

Whether to run the server in debug mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.evaluatorPackage`

The hydra-evaluator package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hydra-evaluator
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.evaluatorSettings`

Settings for the evaluator, written to `/etc/hydra/evaluator.toml`.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.evaluatorSettings.max_concurrent_evals`

How many jobsets to evaluate at once.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.evaluatorSettings.roots_dir`

Where to root the evaluated derivations. It must be the directory `hydra-update-gc-roots` tidies.

**Type:** `absolute path`

**Default:**

```nix
config.services.hydra.gcRootsDir
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.extraConfig`

Extra lines for the Hydra configuration.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.extraEnv`

Extra environment variables for Hydra.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.gcRootsDir`

Directory that holds Hydra garbage collector roots.

**Type:** `absolute path`

**Default:**

```nix
"/nix/var/nix/gcroots/hydra"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.hydraURL`

The base URL for the Hydra webserver instance. Used for links in emails.

**Type:** `string`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.listenHost`

The hostname or address to listen on or `*` to listen on all interfaces.

**Type:** `string`

**Default:**

```nix
"*"
```

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.logo`

Path to a file containing the logo of your Hydra instance.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.maxServers`

Maximum number of starman workers to spawn.

**Type:** `signed integer`

**Default:**

```nix
25
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.maxSpareServers`

Maximum number of spare starman workers to keep.

**Type:** `signed integer`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.minSpareServers`

Minimum number of spare starman workers to keep.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.minimumDiskFree`

Threshold of minimum disk space (GiB) to determine if the queue runner should run or not.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.minimumDiskFreeEvaluator`

Threshold of minimum disk space (GiB) to determine if the evaluator should run or not.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.notificationSender`

Sender email address used for email notifications.

**Type:** `string`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.pluginPath`

Packages whose programs are on the `PATH` of the plugins from outside Hydra and of the commands run by the `RunCommand` plugin, in the evaluator and `hydra-notify`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.curl ]
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.port`

TCP port the web server should listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.package`

The `hydra-queue-runner` package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hydra-queue-runner.override { withOtel = config.services.hydra.queueRunner.otel.enable; }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.awsCredentialsFile`

Path to an AWS credentials file, exported as `AWS_SHARED_CREDENTIALS_FILE` to the queue runner.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.grpc.address`

Address the gRPC listener binds to. Must be reachable from machines running `services.hydra-builder`.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"[::1]"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.grpc.port`

Port the gRPC listener binds to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
50051
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.grpc.unixSocket`

Listen on this Unix socket instead of `address`/`port`, e.g. behind a reverse proxy. Set `SocketUser`, `SocketGroup` and `SocketMode` in `systemd.sockets.hydra-queue-runner-grpc.socketConfig` to control its ownership and mode.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/hydra-queue-runner-grpc.sock"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.mtls`

mTLS material used to authenticate builders.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.mtls.clientCaCertPath`

Client CA certificate path.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.mtls.serverCertPath`

Server certificate path.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.mtls.serverKeyPath`

Server key path.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.otel`

OpenTelemetry (OTLP) tracing options for the queue runner.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.otel.enable`

Whether to enable OpenTelemetry tracing. This builds the queue runner with the `otel` cargo feature and exports spans via OTLP/gRPC, configured through the standard `OTEL_*` environment variables .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.otel.endpoint`

OTLP collector endpoint (`OTEL_EXPORTER_OTLP_ENDPOINT`). The exporter uses gRPC, so point it at the gRPC port (typically 4317).

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://127.0.0.1:4317"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.otel.extraEnv`

Additional `OTEL_*` environment variables not exposed as dedicated options.

**Type:** `attribute set of (optionally newline-terminated) single-line string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  OTEL_TRACES_SAMPLER = "parentbased_traceidratio";
  OTEL_TRACES_SAMPLER_ARG = "0.1";
}
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.otel.headers`

Headers sent to the collector (`OTEL_EXPORTER_OTLP_HEADERS`). They end up in the world-readable systemd unit, so do not put secrets here.

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Example:**

```nix
"authorization=Bearer token"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.otel.protocol`

OTLP protocol (`OTEL_EXPORTER_OTLP_PROTOCOL`).

**Type:** `null or one of "grpc", "http/protobuf", "http/json"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.otel.serviceName`

Service name reported to the collector (`OTEL_SERVICE_NAME`). Defaults to the binary name (`hydra-queue-runner`).

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.rest.address`

Address the REST listener binds to.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"[::1]"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.rest.port`

Port the REST listener binds to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings`

Reloadable settings for the queue runner, written to `/etc/hydra/queue-runner.toml`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.enableFodChecker`

Whether to enable the fixed-output derivation checker, which collects FODs in a separate queue and schedules them on machines advertising the mandatory `FOD` feature.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.buildTimeout`

Default build timeout in seconds for builds without `meta.timeout`. Also used as a floor for dependency-only steps.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
36000
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.concurrentUploadLimit`

Maximum number of concurrent uploads to S3.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.dbUrl`

PostgreSQL database URL.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
config.services.hydra.dbUrl
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.dispatchTriggerTimerInS`

Interval in seconds at which the dispatcher is triggered. A value \<= 0 disables the timer, leaving the dispatcher to be triggered by queue changes only.

**Type:** `signed integer`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.forcedSubstituters`

Substituters every builder is required to have. Builders that do not enable `useSubstitutes` with these substituters are rejected.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.hydraDataDir`

Hydra data directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/hydra"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.machineFreeFn`

Function used to determine "idle" machines.

**Type:** `one of "Dynamic", "DynamicWithMaxJobLimit", "Static"`

**Default:**

```nix
"Static"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.machineSortFn`

Function used to sort machines.

**Type:** `one of "SpeedFactorOnly", "CpuCoreCountWithSpeedFactor", "BogomipsWithSpeedFactor"`

**Default:**

```nix
"SpeedFactorOnly"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.maxConcurrentDownloads`

Maximum number of concurrent downloads per build. Raising this raises the queue runner's memory usage.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.maxDbConnections`

Maximum number of PostgreSQL connections.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
128
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.maxLogSize`

Maximum build log size in bytes before a build fails with `LogLimitExceeded`.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
67108864
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.maxOutputSize`

Per-output NAR size limit in bytes. Builds exceeding it fail with `NarSizeLimitExceeded`. 0 disables the check.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.maxRetries`

Maximum number of retries for a build step.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.maxSilentTime`

Default maximum silent time in seconds for builds without `meta.maxSilent`. Also used as a floor for dependency-only steps.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
3600
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.maxUnsupportedTimeInS`

Time in seconds after which unsupported steps are aborted.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.overflowStore`

Overflow S3 store. Steps referenced only by the listed jobsets are uploaded there instead of to the default store.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.overflowStore.jobsets`

Jobsets (`project:jobset`) whose exclusive steps go to the overflow store.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "nixpkgs:trunk"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.overflowStore.store`

S3 store URI of the overflow bucket.

**Type:** `(optionally newline-terminated) single-line string`

**Example:**

```nix
"s3://overflow?region=eu-west-1"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.queueTriggerTimerInS`

Interval in seconds at which the queue is triggered. A value \<= 0 disables the timer, leaving the queue to be triggered by PostgreSQL notifications only.

**Type:** `signed integer`

**Default:**

```nix
-1
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.remoteStoreAddr`

Remote store addresses.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.retryBackoff`

Additional backoff on top of `retryInterval`.

**Type:** `floating point number`

**Default:**

```nix
3.0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.retryInterval`

Interval in seconds after which a step may be retried.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
60
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.rootsDir`

Directory holding the garbage collector roots.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.hydra.gcRootsDir
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.stepSortFn`

Function used to sort steps.

**Type:** `one of "Legacy", "WithRdeps", "WithCriticalPath"`

**Default:**

```nix
"WithRdeps"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.stopQueueRunAfterInS`

Seconds after which a queue run is interrupted early. A value \<= 0 lets queue runs go on for as long as they need.

**Type:** `signed integer`

**Default:**

```nix
60
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.tokenPaths`

Paths of the accepted authentication tokens.

**Type:** `null or (list of absolute path)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.uploadLocalOutputs`

Whether an output that the remote store lacks but the queue runner's local store holds is uploaded from the local store instead of built. If disabled, it will force a rebuild on the remote store instead of uploading from the local store.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.usePresignedUploads`

Whether builders upload to S3 themselves instead of the queue runner. Requires an S3 remote store as well as substitution on the builders, see `forcedSubstituters`.

Presigned URLs stop working when the credentials that signed them expire. With temporary credentials, such as instance profiles or STS, uploads can fail before `presigned-url-expiry` is reached.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.queueRunner.settings.useSubstitutes`

Whether to substitute paths instead of building them.

**Type:** `boolean`

**Default:**

```nix
config.services.hydra.useSubstitutes
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.sendmail`

The `sendmail` program to send email with, when no [`services.hydra.smtpHost`](#serviceshydrasmtphost) is set. The default is the setuid wrapper that mail servers such as Postfix install.

**Type:** `string`

**Default:**

```nix
"${config.security.wrapperDir}/sendmail"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.smtpHost`

Hostname of the SMTP server to use to send email.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.tracker`

Piece of HTML that is included on all pages.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.useSubstitutes`

Whether to use binary caches for downloading store paths. Note that binary substitutions trigger (a potentially large number of) additional HTTP requests that slow down the queue monitor thread significantly. Also, this Hydra instance will serve those downloaded store paths to its users with its own signature attached as if it had built them itself, so don't enable this feature unless your active binary caches are absolute trustworthy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.enable`

Whether to enable the WebSocket server streaming live build logs to the web interface.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.package`

The hydra-ws package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hydra-ws
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.bind.address`

Address the WebSocket listener binds to.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"[::1]"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.bind.port`

Port the WebSocket listener binds to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9283
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.bind.unixSocket`

Listen on this Unix socket instead of `address`/`port`, e.g. behind a reverse proxy. Set `SocketUser`, `SocketGroup` and `SocketMode` in `systemd.sockets.hydra-ws.socketConfig` to control its ownership and mode.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/hydra-ws.sock"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.settings`

Settings for the WebSocket server, written to `/etc/hydra/ws.toml`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.settings.dbUrl`

PostgreSQL database URL.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
config.services.hydra.dbUrl
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.settings.hydraDataDir`

Hydra data directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/hydra"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.settings.idleGrace`

Idle grace period in seconds before a log tail is stopped.

**Type:** `signed integer`

**Default:**

```nix
128
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)

## `services.hydra.ws.settings.maxDbConnections`

Maximum number of PostgreSQL connections.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
128
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/default.nix)
