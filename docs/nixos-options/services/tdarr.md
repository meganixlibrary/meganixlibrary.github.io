---
title: "services.tdarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tdarr"
license: "MIT"
options: 40
---

# services.tdarr

## `services.tdarr.enable`

Whether to enable Tdarr. This is a convenience option that enables both the server and all configured nodes. For more granular control, use [`services.tdarr.server.enable`](#servicestdarrserverenable) and configure nodes individually.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tdarr](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr)

## `services.tdarr.package`

The tdarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tdarr
```

**Declared in:** [nixos/modules/services/misc/tdarr](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr)

## `services.tdarr.dataDir`

Base directory for Tdarr data.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/tdarr"
```

**Declared in:** [nixos/modules/services/misc/tdarr](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr)

## `services.tdarr.group`

Group under which Tdarr runs.

**Type:** `string`

**Default:**

```nix
"tdarr"
```

**Declared in:** [nixos/modules/services/misc/tdarr](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr)

## `services.tdarr.libraryDir`

Additional directories where your media library is stored

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/mnt/library1"
  "/mnt/library2"
]
```

**Declared in:** [nixos/modules/services/misc/tdarr](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr)

## `services.tdarr.nodes`

Attribute set of Tdarr processing nodes to run on this machine.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.enable`

Whether to enable this Tdarr node.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.package`

Package to use for this Tdarr node.

**Type:** `package`

**Default:**

```nix
config.services.tdarr.package.node
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.cronPluginUpdate`

Cron expression for automatic plugin updates. Empty string disables.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.dataDir`

Data directory for this node.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.tdarr.dataDir}/nodes/${name}"
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.environmentFile`

File containing environment variable overrides for this node, in the format accepted by systemd's `EnvironmentFile`.

Useful for passing secrets like `apiKey` without putting them in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/tdarr-node-env"
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.maxLogSizeMB`

Maximum log file size in megabytes.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.name`

Display name for this node in the Tdarr web UI.

**Type:** `string`

**Default:**

```nix
"${config.networking.hostName}-${name}"
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.pathTranslators`

Path translations between server and node for cross-platform or cross-mount-point file access.

These are written to the node config JSON file because tdarr does not support setting `pathTranslators` via environment variables.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  { server = "/media"; node = "/mnt/media"; }
  { server = "/cache"; node = "/mnt/cache"; }
]
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.pathTranslators.*.node`

Node-side path for path translation.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.pathTranslators.*.server`

Server-side path for path translation.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.pollInterval`

How often the node checks the server for work, in milliseconds.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
2000
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.priority`

Node priority for job assignment.

`-1` means no priority. `0` is the highest priority, `1` is next, and so on.

**Type:** `signed integer`

**Default:**

```nix
-1
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.serverIP`

IP address of the Tdarr server.

Although deprecated in favour of [`services.tdarr.nodes.<name>.serverURL`](#servicestdarrnodesnameserverurl), the node binary still reads this field for internal API calls such as `/api/v2/update-node`. Without it the node falls back to the compiled-in default of `0.0.0.0` and cannot reach the server.

Set this to the same host as `serverURL`. For a remote server this should be the server's IP address, e.g. `"192.168.1.100"`.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"192.168.1.100"
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.serverPort`

Port of the Tdarr server API.

Although deprecated in favour of [`services.tdarr.nodes.<name>.serverURL`](#servicestdarrnodesnameserverurl), the node binary still reads this field for internal API calls. Must match the port in `serverURL` and the server's [`services.tdarr.server.serverPort`](#servicestdarrserverserverport).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.tdarr.server.serverPort
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.serverURL`

Full URL of the Tdarr server this node connects to.

This is the recommended way to specify the server location. When running a local server, the default value is correct. For a remote server set this to e.g. `"http://192.168.1.100:8266"`.

**Type:** `string`

**Default:**

```nix
"http://127.0.0.1:${toString config.services.tdarr.server.serverPort}"
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.startPaused`

Whether the node starts in a paused state.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.type`

Node type.

- `mapped`: Node accesses files directly from the library paths.
- `unmapped`: Node receives files over the network API.

**Type:** `one of "mapped", "unmapped"`

**Default:**

```nix
"mapped"
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.workers.healthcheckCPU`

Number of CPU healthcheck workers. Can be overridden in the web UI.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.workers.healthcheckGPU`

Number of GPU healthcheck workers. Can be overridden in the web UI.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.workers.transcodeCPU`

Number of CPU transcode workers. Can be overridden in the web UI.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.nodes.<name>.workers.transcodeGPU`

Number of GPU transcode workers. Can be overridden in the web UI.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/tdarr/node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/node.nix)

## `services.tdarr.server.enable`

Whether to enable Tdarr server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.package`

Package to use for the Tdarr server.

**Type:** `package`

**Default:**

```nix
config.services.tdarr.package.server
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.auth.enable`

Whether to enable authentication for the Tdarr web UI and API.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.cronPluginUpdate`

Cron expression for automatic plugin updates. Empty string disables.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"0 2 * * *"
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.environmentFile`

File containing environment variable overrides for the server, in the format accepted by systemd's `EnvironmentFile`.

Useful for setting secrets such as `authSecretKey` or `seededApiKey` without exposing them in the Nix store.

Example file contents:

```
authSecretKey=your-secret-key
seededApiKey=tapi_your_api_key_here
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/tdarr-server-env"
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.maxLogSizeMB`

Maximum log file size in megabytes.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.openFirewall`

Whether to open the firewall for the Tdarr server web UI and API ports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.serverBindIP`

Whether to bind to the specific IP in [`services.tdarr.server.serverIP`](#servicestdarrserverserverip).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.serverDualStack`

Enable dual-stack (IPv4/IPv6) networking.

When enabled, the server binds to `::` if IPv6 is available, accepting both IPv4 and IPv6 connections. Useful in Kubernetes and other modern networking setups.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.serverIP`

IP address the server binds to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.serverPort`

Port for server API communication.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8266
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.server.webUIPort`

Port for the Tdarr web UI.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8265
```

**Declared in:** [nixos/modules/services/misc/tdarr/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr/server.nix)

## `services.tdarr.user`

User account under which Tdarr runs.

**Type:** `string`

**Default:**

```nix
"tdarr"
```

**Declared in:** [nixos/modules/services/misc/tdarr](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tdarr)
