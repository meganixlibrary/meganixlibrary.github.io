---
title: "services.soloist"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.soloist"
license: "MIT"
options: 10
---

# services.soloist

## `services.soloist.enable`

Whether to enable Spotify Soloist, a headless Spotify Connect client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.package`

The soloist package to use.

**Type:** `package`

**Default:**

```nix
pkgs.soloist
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.apiKeyFile`

File containing the Spotify Soloist API key.

Generate one from the [Spotify for Developers dashboard](https://developer.spotify.com/dashboard/soloist).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/soloist-api-key"
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.cacheSize`

Maximum playback cache size in MB. Use 0 for no limit (the default when unset). Values must be 0 or at least 100.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Example:**

```nix
500
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.deviceName`

Name advertised to Spotify Connect controllers on the local network. Select this name in the Spotify app to start playback on this device.

**Type:** `non-empty string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.extraArgs`

Extra command-line arguments to pass to `soloist`. See <https://developer.spotify.com/documentation/soloist/reference/command-line>.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
]
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.initialVolume`

Initial volume from 0 to 100.

**Type:** `null or integer between 0 and 100 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
40
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.pipewireDevice`

Route audio to a specific PipeWire node name or ID instead of the system's default audio output.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"alsa_output.usb-foobar-00.analog-stereo"
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.verbose`

Enable verbose logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)

## `services.soloist.websocketAddress`

Address and port (`ADDR:PORT`) to enable the local WebSocket API on. Use port 0 to let the operating system choose a free port. If unset, the WebSocket API stays disabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1:0"
```

**Declared in:** [nixos/modules/services/audio/soloist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/soloist.nix)
