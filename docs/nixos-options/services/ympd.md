---
title: "services.ympd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ympd"
license: "MIT"
options: 4
---

# services.ympd

## `services.ympd.enable`

Whether to enable ympd, the MPD Web GUI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/ympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/ympd.nix)

## `services.ympd.mpd.host`

The host where MPD is listening.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/audio/ympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/ympd.nix)

## `services.ympd.mpd.port`

The port where MPD is listening.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.mpd.settings.port
```

**Example:**

```nix
6600
```

**Declared in:** [nixos/modules/services/audio/ympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/ympd.nix)

## `services.ympd.webPort`

The port where ympd's web interface will be available.

**Type:** `string or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
"8080"
```

**Example:**

```nix
"ssl://8080:/path/to/ssl-private-key.pem"
```

**Declared in:** [nixos/modules/services/audio/ympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/ympd.nix)
