---
title: "services.livekit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.livekit"
license: "MIT"
options: 26
---

# services.livekit

## `services.livekit.enable`

Whether to enable the livekit server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.package`

The livekit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.livekit
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.ingress.enable`

Whether to enable the livekit ingress service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.package`

The livekit-ingress package to use.

**Type:** `package`

**Default:**

```nix
pkgs.livekit-ingress
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) passed to the service.

Use this to specify `LIVEKIT_API_KEY` and `LIVEKIT_API_SECRET`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.openFirewall.rtc`

Open WebRTC ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.openFirewall.rtmp`

Open RTMP port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.openFirewall.whip`

Open WHIP port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.settings`

LiveKit Ingress configuration.

See <https://github.com/livekit/ingress?tab=readme-ov-file#config> for possible options.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cpu_cost = {
    rtmp_cpu_cost = 3.0;
    whip_cpu_cost = 1.0;
  };
  prometheus_port = 9039;
}
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.settings.redis.address`

Address or hostname and port for redis connection

**Type:** `null or string`

**Default:**

```nix
"Host and port of the local livekit redis instance, if enabled, or null"
```

**Example:**

```nix
"redis.example.com:6379"
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.settings.rtc_config.port_range_end`

End of UDP port range for WebRTC

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
51000
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.settings.rtc_config.port_range_start`

Start of UDP port range for WebRTC

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
50000
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.settings.rtc_config.use_external_ip`

When set to true, attempts to discover the host's public IP via STUN. This is useful for cloud environments such as AWS & Google where hosts have an internal IP that maps to an external one.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.settings.rtmp_port`

TCP port for RTMP connections. -1 to disable

**Type:** `integer between -1 and 65535 (both inclusive)`

**Default:**

```nix
1935
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.ingress.settings.whip_port`

TCP port for WHIP connections. -1 to disable

**Type:** `integer between -1 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/networking/livekit-ingress.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit-ingress.nix)

## `services.livekit.keyFile`

LiveKit key file holding one or multiple application secrets. Use `livekit-server generate-keys` to generate a random key name and secret.

The file should have the format `<keyname>: <secret>`. Example: `lk-jwt-service: f6lQGaHtM5HfgZjIcec3cOCRfiDqIine4CpZZnqdT5cE`

Individual key/secret pairs need to be passed to clients to connect to this instance.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.openFirewall`

Opens port range for LiveKit on the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.redis.createLocally`

Whether to set up a local redis instance.

**Type:** `boolean`

**Default:**

```nix
"true if any other Livekit component is enabled locally else false"
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.redis.host`

Address to bind local redis instance to.

**Type:** `null or string`

**Default:**

```nix
"127.0.0.1 if config.services.livekit.redis.createLocally else null"
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.redis.port`

Port to bind local redis instance to.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.settings`

LiveKit configuration file expressed in nix.

For an example configuration, see <https://docs.livekit.io/home/self-hosting/deployment/#configuration>. For all possible values, see <https://github.com/livekit/livekit/blob/master/config-sample.yaml>.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.settings.port`

Main TCP port for RoomService and RTC endpoint.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7880
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.settings.redis.address`

Host and port used to connect to a redis instance.

**Type:** `null or string`

**Default:**

```nix
Local Redis host/port when a local ingress component is enabled else null
```

**Example:**

```nix
"redis.example.com:6379"
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.settings.rtc.port_range_end`

End of UDP port range for WebRTC

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
51000
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.settings.rtc.port_range_start`

Start of UDP port range for WebRTC

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
50000
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)

## `services.livekit.settings.rtc.use_external_ip`

When set to true, attempts to discover the host's public IP via STUN. This is useful for cloud environments such as AWS & Google where hosts have an internal IP that maps to an external one.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/livekit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/livekit.nix)
