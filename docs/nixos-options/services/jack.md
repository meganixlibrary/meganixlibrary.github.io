---
title: "services.jack"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jack"
license: "MIT"
options: 10
---

# services.jack

## `services.jack.alsa.enable`

Route audio to/from generic ALSA-using applications using ALSA JACK PCM plugin.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.alsa.support32Bit`

Whether to support sound for 32-bit ALSA applications on 64-bit system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.jackd.enable`

Whether to enable JACK Audio Connection Kit. You need to add yourself to the "jackaudio" group .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.jackd.extraOptions`

Specifies startup command line arguments to pass to JACK server.

**Type:** `list of string`

**Default:**

```nix
[
  "-dalsa"
]
```

**Example:**

```nix
[ "-dalsa" "--device" "hw:1" ];
```

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.jackd.session`

Commands to run after JACK is started.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.loopback.enable`

Create ALSA loopback device, instead of using PCM plugin. Has broader application support (things like Steam will work), but may need fine-tuning for concrete hardware.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.loopback.config`

ALSA config for loopback device.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.loopback.dmixConfig`

For music production software that still doesn't support JACK natively you would like to put buffer/period adjustments here to decrease dmix device latency.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  period_size 2048
  periods 2
''
```

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.loopback.index`

Index of an ALSA loopback device.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)

## `services.jack.loopback.session`

Additional commands to run to setup loopback device.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/audio/jack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jack.nix)
