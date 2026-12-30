---
title: "services.tailscale"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tailscale"
license: "MIT"
options: 31
---

# services.tailscale

## `services.tailscale.enable`

Whether to enable Tailscale client daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.package`

The tailscale package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tailscale
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.authKeyFile`

A file containing the auth key. Tailscale will be automatically started if provided.

Services that bind to Tailscale IPs should order using [`systemd.services.<name>.after`](../systemd/services.md#systemdservicesnameafter) `tailscaled-autoconnect.service`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/tailscale_key"
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.authKeyParameters`

Extra parameters to pass after the auth key. See <https://tailscale.com/kb/1215/oauth-clients#registering-new-nodes-using-oauth-credentials>

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.authKeyParameters.baseURL`

Base URL for the Tailscale API.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.authKeyParameters.ephemeral`

Whether to register as an ephemeral node.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.authKeyParameters.preauthorized`

Whether to skip manual device approval.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.derper.enable`

Whether to enable Tailscale Derper. See upstream doc <https://tailscale.com/kb/1118/custom-derp-servers> how to configure it on clients.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tailscale-derper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-derper.nix)

## `services.tailscale.derper.package`

The derper package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tailscale.derper
```

**Declared in:** [nixos/modules/services/networking/tailscale-derper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-derper.nix)

## `services.tailscale.derper.configureNginx`

Whether to enable nginx reverse proxy for derper. When enabled, nginx will proxy requests to the derper service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tailscale-derper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-derper.nix)

## `services.tailscale.derper.domain`

Domain name under which the derper server is reachable.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/tailscale-derper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-derper.nix)

## `services.tailscale.derper.openFirewall`

Whether to open the firewall for the specified port. Derper requires the used ports to be opened, otherwise it doesn't work as expected.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tailscale-derper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-derper.nix)

## `services.tailscale.derper.port`

The port the derper process will listen on. This is not the port tailscale will connect to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8010
```

**Declared in:** [nixos/modules/services/networking/tailscale-derper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-derper.nix)

## `services.tailscale.derper.stunPort`

STUN port to listen on. See online docs <https://tailscale.com/kb/1118/custom-derp-servers#prerequisites> on how to configure a different external port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3478
```

**Declared in:** [nixos/modules/services/networking/tailscale-derper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-derper.nix)

## `services.tailscale.derper.verifyClients`

Whether to verify clients against a locally running tailscale daemon if they are allowed to connect to this node or not.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tailscale-derper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-derper.nix)

## `services.tailscale.disableTaildrop`

Whether to disable the Taildrop feature for sending files between nodes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.disableUpstreamLogging`

Whether to disable Tailscaled from sending debug logging upstream.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.extraDaemonFlags`

Extra flags to pass to `tailscaled`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-logs-no-support"
]
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.extraSetFlags`

Extra flags to pass to `tailscale set`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--advertise-exit-node"
]
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.extraUpFlags`

Extra flags to pass to `tailscale up`. Only applied if [`services.tailscale.authKeyFile`](#servicestailscaleauthkeyfile) is specified.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--ssh"
]
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.interfaceName`

The interface name for tunnel traffic. Use "userspace-networking" (beta) to not use TUN.

**Type:** `string`

**Default:**

```nix
"tailscale0"
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.openFirewall`

Whether to open the firewall for the specified port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.permitCertUid`

Username or user ID of the user allowed to to fetch Tailscale TLS certificates for the node.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.port`

The port to listen on for tunnel traffic (0=autoselect).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
41641
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.relayServerPort`

The port to use for Tailscale peer relay.

Set to a port number to enable, `""` to explicitly disable, or `null` (default) to leave the setting unmanaged.

Note: Tailscale settings are persistent. If you previously set a port and now want to disable it, set this to `""`, or run `tailscale set --relay-server-port=""` manually. Setting it back to `null` will leave the last configured port active in Tailscale's state.

See <https://tailscale.com/docs/features/peer-relay>

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "" (singular enum)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)

## `services.tailscale.serve.enable`

Whether to enable Tailscale Serve configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tailscale-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-serve.nix)

## `services.tailscale.serve.configFile`

Path to a Tailscale Serve configuration file in JSON format. If set, this takes precedence over [`services.tailscale.serve.services`](#servicestailscaleserveservices).

See <https://tailscale.com/kb/1589/tailscale-services-configuration-file> for the configuration format.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/tailscale-serve.json"
```

**Declared in:** [nixos/modules/services/networking/tailscale-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-serve.nix)

## `services.tailscale.serve.services`

Services to configure for Tailscale Serve.

Each attribute name should be the service name (without the `svc:` prefix). The `svc:` prefix will be added automatically.

See <https://tailscale.com/kb/1589/tailscale-services-configuration-file> for details.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  web-server = {
    endpoints = {
      "tcp:443" = "https://localhost:443";
    };
  };
  api = {
    endpoints = {
      "tcp:8080" = "http://localhost:8080";
    };
    advertised = true;
  };
}
```

**Declared in:** [nixos/modules/services/networking/tailscale-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-serve.nix)

## `services.tailscale.serve.services.<name>.advertised`

Whether the service should accept new connections. Defaults to `true` when not specified.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tailscale-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-serve.nix)

## `services.tailscale.serve.services.<name>.endpoints`

Map of incoming traffic patterns to local targets.

Keys should be in the format `<protocol>:<port>` or `<protocol>:<port-range>`. Currently only `tcp` protocol is supported.

Values should be in the format `<protocol>://<host:port>` where protocol is `http`, `https`, or `tcp`.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "tcp:443" = "https://localhost:443";
  "tcp:8080" = "http://localhost:8080";
}
```

**Declared in:** [nixos/modules/services/networking/tailscale-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-serve.nix)

## `services.tailscale.useRoutingFeatures`

Enables settings required for Tailscale's routing features like subnet routers and exit nodes.

To use these these features, you will still need to call `sudo tailscale up` with the relevant flags like `--advertise-exit-node` and `--exit-node`.

When set to `client` or `both`, reverse path filtering will be set to loose instead of strict. When set to `server` or `both`, IP forwarding will be enabled.

**Type:** `one of "none", "client", "server", "both"`

**Default:**

```nix
"none"
```

**Example:**

```nix
"server"
```

**Declared in:** [nixos/modules/services/networking/tailscale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale.nix)
