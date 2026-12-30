---
title: "services.nextcloud-spreed-signaling"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nextcloud-spreed-signaling"
license: "MIT"
options: 32
---

# services.nextcloud-spreed-signaling

## `services.nextcloud-spreed-signaling.enable`

Whether to enable Spreed standalone signaling server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.package`

The nextcloud-spreed-signaling package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nextcloud-spreed-signaling
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.backends`

A list of backends from which clients are allowed to connect from. The name of the attribute will be used as the backend id.

Each backend will have isolated rooms, i.e. clients connecting to room "abc12345" on backend 1 will be in a different room than clients connected to a room with the same name on backend 2. Also sessions connected from different backends will not be able to communicate with each other.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nextcloud = {
    secretFile = "/run/secrets/nextcloud-secret";
    urls = [
      "https://cloud.example.com"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.backends.<name>.secretFile`

The path to the file containing the value for `backends.<name>.secret`.

Shared secret for requests from and to the backend servers.

This must be the same value as configured in the Nextloud Talk admin UI.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/backends.<name>.secret"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.backends.<name>.urls`

List of URLs of the Nextcloud instance

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.configureNginx`

Whether to set up and configure an nginx virtual host according to upstream's recommendations.

The virtualHost domain must be specified under `config.services.nextcloud-spreed-signaling.hostName` if this is enabled.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.group`

Group under which to run the Spreed signaling server.

**Type:** `string`

**Default:**

```nix
"nextcloud-spreed-signaling"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.hostName`

The host name to bind the nginx virtual host to, if `config.services.nextcloud-spreed-signaling.configureNginx` is set to `true`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"talk.mydomain.org"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings`

Declarative configuration. Refer to <https://github.com/strukturag/nextcloud-spreed-signaling/blob/master/server.conf.in> for a list of available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.app.debug`

Set to "true" to install pprof debug handlers. Access will only be possible from IPs allowed through IPs declared in `config.services.nextcloud-spreed-signaling.settings.stats.allowed_ips`.

See "https://golang.org/pkg/net/http/pprof/" for further information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.backend.allowall`

Allow any hostname as backend endpoint. This is insecure and not advised.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.backend.backendtype`

Type of backend configuration. Defaults to "static".

Possible values:

- static: A comma-separated list of backends is given in the "backends" option (derived from `config.services.nextcloud-spreed-signaling.backends`)
- etcd: Backends are retrieved from an etcd cluster.

**Type:** `one of "static", "etcd"`

**Default:**

```nix
"static"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.backend.connectionsperhost`

Maximum number of concurrent backend connections per host

**Type:** `positive integer, meaning >0`

**Default:**

```nix
8
```

**Example:**

```nix
12
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.backend.timeout`

Timeout in seconds for requests to the backend

**Type:** `positive integer, meaning >0`

**Default:**

```nix
10
```

**Example:**

```nix
30
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.clients.internalsecretFile`

The path to the file containing the value for `clients.internalsecret`.

Shared secret for connections from internal clients. This must be the same value as configured in the respective internal services.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/clients.internalsecret"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.etcd.endpoints`

List of static etcd endpoints to connect to.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "127.0.0.1:2379"
]
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.grpc.listen`

IP and port to listen on for GRPC requests. Leave `null` to disable the listener.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1:9090"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.grpc.targets`

For target type `static`: List of GRPC targets to connect to for clustering mode.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "192.168.0.1:9090"
]
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.http.listen`

IP and port to listen on for HTTP requests, in the format of `ip:port`.

If set to `null`, will not spawn a HTTP listener at all.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1:8080"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.https.certificate`

Path to the certificate used for the HTTPS listener. Must be set if `config.services.nextcloud-spreed-signaling.settings.https.listen` is not `null`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nginx/ssl/server.crt"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.https.key`

Path to the private key used for the HTTPS listener. Must be set if `config.services.nextcloud-spreed-signaling.settings.https.listen` is not `null`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nginx/ssl/server.key"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.https.listen`

IP and port to listen on for HTTPS requests, in the format of `ip:port`.

If set, must also specify `config.services.nextcloud-spreed-signaling.settings.https.certificate` and `config.services.nextcloud-spreed-signaling.settings.https.key`. If set to `null`, will not spawn a HTTPS listener at all.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1:8443"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.mcu.type`

The type of MCU to use. Leave empty to disable MCU functionality.

**Type:** `null or one of "janus", "proxy"`

**Default:**

```nix
null
```

**Example:**

```nix
"janus"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.nats.url`

URL of one or more NATS backends to use.

This can be set to `nats://loopback` to process NATS messages internally instead.

**Type:** `list of string`

**Default:**

```nix
[
  "nats://loopback"
]
```

**Example:**

```nix
[
  "nats://localhost:4222"
]
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.sessions.blockkeyFile`

The path to the file containing the value for `sessions.blockkey`.

Key for encrypting data in the sessions. Must be either 16, 24, or 32 bytes. Generate one using `openssl rand -hex 16`

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/sessions.blockkey"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.sessions.hashkeyFile`

The path to the file containing the value for `sessions.hashkey`.

Secret value used to generate the checksums of sessions. This should be a random string of 32 or 64 bytes. Generate one using `openssl rand -hex 32`

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/sessions.hashkey"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.stats.allowed_ips`

List of IP addresses that are allowed to access the debug, stats and metrics endpoints.

Leave empty or `null` to only allow access from localhost.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.turn.apikeyFile`

The path to the file containing the value for `turn.apikey`.

API key that the MCU will need to send when requesting TURN credentials.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/turn.apikey"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.turn.secretFile`

The path to the file containing the value for `turn.secret`.

The shared secret to use for generating TURN credentials. This must be the same as on the TURN server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/turn.secret"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.settings.turn.servers`

A list of TURN servers to use. Leave empty to disable the TURN REST API.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "turn:1.2.3.4:9991?transport=udp"
]
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.stateDir`

Directory used for state & config files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/nextcloud-spreed-signaling"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)

## `services.nextcloud-spreed-signaling.user`

User account under which to run the Spreed signaling server.

**Type:** `string`

**Default:**

```nix
"nextcloud-spreed-signaling"
```

**Declared in:** [nixos/modules/services/networking/nextcloud-spreed-signaling.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nextcloud-spreed-signaling.nix)
