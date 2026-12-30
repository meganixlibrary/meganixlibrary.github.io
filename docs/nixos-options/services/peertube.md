---
title: "services.peertube"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.peertube"
license: "MIT"
options: 28
---

# services.peertube

## `services.peertube.enable`

Whether to enable Peertube.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.enableWebHttps`

Whether clients will access your PeerTube instance with HTTPS. Does NOT configure the PeerTube webserver itself to listen for incoming HTTPS connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.package`

The peertube package to use.

**Type:** `package`

**Default:**

```nix
pkgs.peertube
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.configureNginx`

Configure nginx as a reverse proxy for peertube.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.dataDirs`

Allow access to custom data locations.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/opt/peertube/storage"
  "/var/cache/peertube"
]
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.database.createLocally`

Configure local PostgreSQL database server for PeerTube.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.database.host`

Database host address or unix socket.

**Type:** `string`

**Default:**

```nix
if config.services.peertube.database.createLocally
then "/run/postgresql"
else null
```

**Example:**

```nix
"192.168.15.47"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"peertube"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.database.passwordFile`

Password for PostgreSQL database.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/peertube/password-postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"peertube"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.group`

Group under which Peertube runs.

**Type:** `string`

**Default:**

```nix
"peertube"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.listenHttp`

The port that the local PeerTube web server will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9000
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.listenWeb`

The public-facing port that PeerTube will be accessible at (likely 80 or 443 if running behind a reverse proxy). Clients will try to access PeerTube at this port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9000
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.localDomain`

The domain serving your PeerTube instance.

**Type:** `string`

**Example:**

```nix
"peertube.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.redis.enableUnixSocket`

Use Unix socket.

**Type:** `boolean`

**Default:**

```nix
config.services.peertube.redis.createLocally
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.redis.createLocally`

Configure local Redis server for PeerTube.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.redis.host`

Redis host.

**Type:** `null or string`

**Default:**

```nix
if config.services.peertube.redis.createLocally && !config.services.peertube.redis.enableUnixSocket
then "127.0.0.1"
else null
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.redis.passwordFile`

Password for redis database.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/peertube/password-redis-db"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.redis.port`

Redis port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if config.services.peertube.redis.createLocally && config.services.peertube.redis.enableUnixSocket
then null
else 6379
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.secrets.secretsFile`

Secrets to run PeerTube. Generate one using `openssl rand -hex 32`

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/peertube"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.serviceEnvironmentFile`

Set environment variables for the service. Mainly useful for setting the initial root password. For example write to file: PT_INITIAL_ROOT_PASSWORD=changeme

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/peertube/password-init-root"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.settings`

Configuration for peertube.

**Type:** `open submodule of (JSON value)`

**Example:**

```nix
{
  listen = {
    hostname = "0.0.0.0";
  };
  log = {
    level = "debug";
  };
  storage = {
    tmp = "/opt/data/peertube/storage/tmp/";
    logs = "/opt/data/peertube/storage/logs/";
    cache = "/opt/data/peertube/storage/cache/";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.settings.video_transcription.enabled`

Enable automatic transcription of videos.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.settings.video_transcription.engine_path`

Custom engine path for local transcription.

**Type:** `absolute path or string`

**Default:**

```nix
if config.services.peertube.settings.video_transcription.enabled then
  lib.getExe pkgs.whisper-ctranslate2
else
  "Set `services.peertube.settings.video_transcription.enabled = true`."
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.smtp.createLocally`

Configure local Postfix SMTP server for PeerTube.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.smtp.passwordFile`

Password for smtp server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/peertube/password-smtp"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)

## `services.peertube.user`

User account under which Peertube runs.

**Type:** `string`

**Default:**

```nix
"peertube"
```

**Declared in:** [nixos/modules/services/web-apps/peertube.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube.nix)
