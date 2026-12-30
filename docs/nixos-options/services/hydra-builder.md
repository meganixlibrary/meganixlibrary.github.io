---
title: "services.hydra-builder"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hydra-builder"
license: "MIT"
options: 31
---

# services.hydra-builder

## `services.hydra-builder.enable`

Whether to enable the Hydra build agent, which connects to the queue runner over gRPC and executes builds.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.package`

The `hydra-builder` package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hydra-builder.override { withOtel = config.services.hydra-builder.otel.enable; }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.authorizationFile`

Path to a file holding the authorization token, as an alternative to `mtls`. The token has to be listed in the queue runner's [`services.hydra.queueRunner.settings.tokenPaths`](hydra.md#serviceshydraqueuerunnersettingstokenpaths).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.mtls`

mTLS material used to authenticate against the queue runner.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.mtls.clientCertPath`

Client certificate path.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.mtls.clientKeyPath`

Client key path.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.mtls.domainName`

Domain name the server certificate is validated against.

**Type:** `(optionally newline-terminated) single-line string`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.mtls.serverRootCaCertPath`

Server root CA certificate path.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.otel`

OpenTelemetry (OTLP) tracing options for the builder.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.otel.enable`

Whether to enable OpenTelemetry tracing. This builds the builder with the `otel` cargo feature and exports spans via OTLP/gRPC, configured through the standard `OTEL_*` environment variables .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.otel.endpoint`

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

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.otel.extraEnv`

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

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.otel.headers`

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

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.otel.protocol`

OTLP protocol (`OTEL_EXPORTER_OTLP_PROTOCOL`).

**Type:** `null or one of "grpc", "http/protobuf", "http/json"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.otel.serviceName`

Service name reported to the collector (`OTEL_SERVICE_NAME`). Defaults to the binary name (`hydra-builder`).

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.queueRunnerAddr`

Address of the queue runner's gRPC endpoint, see `services.hydra.queueRunner.grpc`.

**Type:** `(optionally newline-terminated) single-line string`

**Example:**

```nix
"http://hydra.example.org:50051"
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings`

Builder settings, written to `/etc/hydra/builder.toml`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.buildCores`

Cores made available to each build (`NIX_BUILD_CORES`). 0 means all available cores.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
config.nix.settings.cores
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.buildDirAvailThreshold`

Percentage of free space on the Nix build directory below which jobs stop being scheduled on this machine.

**Type:** `floating point number`

**Default:**

```nix
10.0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.cpuPsiThreshold`

CPU PSI over the last 10s above which jobs stop being scheduled on this machine.

**Type:** `floating point number`

**Default:**

```nix
75.0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.ioPsiThreshold`

IO PSI over the last 10s above which jobs stop being scheduled on this machine. `null` disables this check.

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.load1Threshold`

Load1 above which jobs stop being scheduled on this machine. Only used when PSI is unavailable.

**Type:** `floating point number`

**Default:**

```nix
8.0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.mandatoryFeatures`

Features a step must request to be scheduled on this builder.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "FOD"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.maxJobs`

Maximum number of concurrent jobs. Only honoured when the queue runner's [`services.hydra.queueRunner.settings.machineFreeFn`](hydra.md#serviceshydraqueuerunnersettingsmachinefreefn) takes job limits into account.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.memPsiThreshold`

Memory PSI over the last 10s above which jobs stop being scheduled on this machine.

**Type:** `floating point number`

**Default:**

```nix
80.0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.pingInterval`

Interval in seconds at which pings are sent to the queue runner.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.speedFactor`

Speed factor of this machine, relative to the other builders.

**Type:** `positive integer, meaning >0, or floating point number`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.storeAvailThreshold`

Percentage of free space on `/nix/store` below which jobs stop being scheduled on this machine.

**Type:** `floating point number`

**Default:**

```nix
10.0
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.supportedFeatures`

Features this builder supports. `null` reads `system-features` from Nix; an empty list advertises none.

**Type:** `null or (list of (optionally newline-terminated) single-line string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "big-parallel"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.systems`

Systems this builder can build for. `null` reads `system` and `extra-platforms` from Nix; an empty list advertises none.

**Type:** `null or (list of (optionally newline-terminated) single-line string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "x86_64-linux"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)

## `services.hydra-builder.settings.useSubstitutes`

Whether the builder substitutes paths instead of fetching them from the queue runner.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/hydra/builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/hydra/builder.nix)
