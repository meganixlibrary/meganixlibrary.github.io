---
title: "services.komodo-periphery"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.komodo-periphery"
license: "MIT"
options: 41
---

# services.komodo-periphery

## `services.komodo-periphery.enable`

Whether to enable Periphery, a multi-server Docker and Git deployment agent by Komodo.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.package`

The komodo package to use.

**Type:** `package`

**Default:**

```nix
pkgs.komodo
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.auth.corePublicKeys`

(v2.0+) Accepted public keys to allow Core(s) to connect. Accepts Spki base64 DER directly or can reference files using `file:/path/to/core.pub` prefix. You can mix direct keys and file references.

For better security, use the `file:` prefix to reference secret files.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  # Direct key value
  "MCowBQYDK2VuAyEATZgrjGHeF0KJUe0+n77+qAWOg3YzEzXOmQWaRgO3OGQ="
  # Reference secret files
  "file:${config.age.secrets.komodo-core1-pub.path}"
  "file:${config.age.secrets.komodo-core2-pub.path}"
]
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.auth.privateKey`

(v2.0+) Private key used with the Noise handshake.

Use `file:/path/to/file` prefix to load from a file. If the file doesn't exist, Periphery will generate and write a new key to the path.

If empty, defaults to `file:${rootDirectory}/keys/periphery.key`.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
# Reference a secret file
"file:${config.age.secrets.komodo-private-key.path}"

# Or direct path
"file:/run/secrets/komodo-private-key"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.buildDir`

Directory for Komodo Periphery to manage builds. If null, defaults to `${rootDirectory}/builds`.

**Type:** `null or absolute path`

**Default:**

```nix
"${config.services.komodo-periphery.rootDirectory}/builds"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.configFile`

Path to the Periphery configuration file.

- If `null` (default), a configuration file will be automatically generated from the module options (recommended for most users).
- If set to a path, that file will be used directly as the configuration file.
- You can also use `pkgs.writeText` to write configuration inline in your NixOS configuration.

When using a custom config file, all other module options (except `package`, `user`, `group`, `environment`, and `environmentFile`) will be ignored.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
# Option 1: Use an existing config file
"/etc/komodo/periphery.toml"

# Option 2: Write config inline using pkgs.writeText
pkgs.writeText "periphery.toml" ''
  root_directory = "/var/lib/komodo-periphery"

  logging.level = "info"
  logging.stdio = "standard"
''
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.containerStatsPollingRate`

Container stats polling interval.

**Type:** `string`

**Default:**

```nix
"30-sec"
```

**Example:**

```nix
"1-min"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.defaultTerminalCommand`

(v2.0+) Default terminal command used to initialize the shell.

**Type:** `string`

**Default:**

```nix
"bash"
```

**Example:**

```nix
"zsh"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.disableContainerTerminals`

(v2.0+) Disable remote container shell access through Periphery.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.disableTerminals`

Disable remote shell access through Periphery.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.dockerHost`

Docker host socket URI to use for container operations. If null, uses the default Docker socket and automatically enables Docker. Set this to use alternative container runtimes like Podman or remote Docker hosts.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
# Podman rootless
"unix:///run/user/1000/podman/podman.sock"

# Podman rootful
"unix:///run/podman/podman.sock"

# Remote Docker
"tcp://192.168.1.100:2375"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.environment`

Environment variables to set for the service.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DOCKER_HOST = "unix:///var/run/docker.sock";
  RUST_LOG = "komodo=debug";
}
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.environmentFile`

Environment file for additional configuration via environment variables.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/komodo-periphery.env"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.excludeDiskMounts`

Exclude these mount paths from disk reporting.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/tmp"
  "/boot"
]
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.extraSettings`

Extra settings to add to the generated TOML config.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  secrets = {
    GITHUB_TOKEN = "ghp_xxxx";
  };
}
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.group`

Group under which the Periphery agent runs.

**Type:** `string`

**Default:**

```nix
"komodo-periphery"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.inbound.allowedIps`

Limit the IP addresses which can connect to Periphery. Supports IPv4/IPv6 addresses and subnets. Empty list allows all connections.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "::ffff:12.34.56.78"
  "10.0.10.0/24"
]
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.inbound.bindIp`

IP address the periphery server will bind to. The default allows external IPv4 and IPv6 connections.

**Type:** `string`

**Default:**

```nix
"[::]"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.inbound.port`

Port for the inbound Periphery server to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8120
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.inbound.serverEnabled`

Enable the inbound connection server for Core -> Periphery connections. If null, defaults to false when `outbound.coreAddress` is defined, otherwise true.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.inbound.ssl.enable`

Whether to enable (v2.0+) SSL/TLS support for inbound connections.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.inbound.ssl.certFile`

Path to SSL certificate file. If the file doesn't exist and SSL is enabled, self-signed certificate will be generated using openssl.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.komodo-periphery.rootDirectory}/ssl/cert.pem"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.inbound.ssl.keyFile`

Path to SSL key file. If the file doesn't exist and SSL is enabled, self-signed keys will be generated using openssl.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.komodo-periphery.rootDirectory}/ssl/key.pem"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.includeDiskMounts`

Only include these mount paths in disk reporting.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/mnt/data"
  "/mnt/backup"
]
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.legacyComposeCli`

Use `docker-compose` instead of `docker compose`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.logging.level`

Logging verbosity level.

**Type:** `one of "off", "error", "warn", "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.logging.opentelemetryScopeName`

(v2.0+) OpenTelemetry scope name attached to telemetry.

**Type:** `string`

**Default:**

```nix
"Komodo"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.logging.opentelemetryServiceName`

(v2.0+) OpenTelemetry service name attached to telemetry.

**Type:** `string`

**Default:**

```nix
"Periphery"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.logging.otlpEndpoint`

OpenTelemetry OTLP endpoint for traces.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"http://localhost:4317"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.logging.pretty`

(v2.0+) Enable human-readable logging (multi-line).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.logging.stdio`

Logging format for stdout/stderr.

**Type:** `one of "standard", "json", "none"`

**Default:**

```nix
"standard"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.outbound.connectAs`

(v2.0+) The Server this Periphery agent should connect as. Must match an existing Server name or id.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"server-name"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.outbound.coreAddress`

(v2.0+) The address of Komodo Core. Must be reachable from this host. If provided, Periphery will operate in outbound mode.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"demo.komo.do"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.outbound.onboardingKeyFile`

(v2.0+) Path to file containing the onboarding key. This will be passed via `PERIPHERY_ONBOARDING_KEY_FILE` environment variable.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${config.age.secrets.komodo-onboarding.path}"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.passkeyFiles`

Path to file containing passkeys (v1.X compatibility). This will be passed via `PERIPHERY_PASSKEYS_FILE` environment variable. Consider migrating to the new v2.0+ authentication mechanism.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/komodo-passkey"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.prettyStartupConfig`

(v2.0+) Enable human-readable startup config log (multi-line).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.repoDir`

Directory for Komodo Periphery to manage repos. If null, defaults to `${rootDirectory}/repos`.

**Type:** `null or absolute path`

**Default:**

```nix
"${config.services.komodo-periphery.rootDirectory}/repos"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.rootDirectory`

Root directory for Komodo Periphery data.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/komodo-periphery"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.stackDir`

Directory for Komodo Periphery to manage stacks. If null, defaults to `${rootDirectory}/stacks`.

**Type:** `null or absolute path`

**Default:**

```nix
"${config.services.komodo-periphery.rootDirectory}/stacks"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.statsPollingRate`

System stats polling interval.

**Type:** `string`

**Default:**

```nix
"5-sec"
```

**Example:**

```nix
"10-sec"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)

## `services.komodo-periphery.user`

User under which the Periphery agent runs.

**Type:** `string`

**Default:**

```nix
"komodo-periphery"
```

**Declared in:** [nixos/modules/services/admin/komodo-periphery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/komodo-periphery.nix)
