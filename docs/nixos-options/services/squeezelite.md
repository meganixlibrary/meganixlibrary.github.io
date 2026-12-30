---
title: "services.squeezelite"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.squeezelite"
license: "MIT"
options: 7
---

# services.squeezelite

## `services.squeezelite.enable`

Whether to enable Squeezelite, a software Squeezebox emulator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/squeezelite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/squeezelite.nix)

## `services.squeezelite.package`

The squeezelite package to use.

**Type:** `package`

**Default:**

```nix
if config.services.squeezelite.pulseaudio.enable then pkgs.squeezelite-pulse else pkgs.squeezelite
```

**Declared in:** [nixos/modules/services/audio/squeezelite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/squeezelite.nix)

## `services.squeezelite.extraArgs`

Additional command line arguments to pass to Squeezelite.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/audio/squeezelite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/squeezelite.nix)

## `services.squeezelite.mutableName`

store name in file, controllable by server

**Type:** `boolean`

**Default:**

```nix
config.services.squeezelite.name == null
```

**Declared in:** [nixos/modules/services/audio/squeezelite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/squeezelite.nix)

## `services.squeezelite.name`

name to report to server

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/squeezelite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/squeezelite.nix)

## `services.squeezelite.pulseaudio.enable`

Whether to enable pulseaudio support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/squeezelite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/squeezelite.nix)

## `services.squeezelite.pulseaudio.group`

group for accessing to pulseaudio socket

**Type:** `string`

**Default:**

```nix
if config.services.pulseaudio.systemWide then "pulse-access" else "pipewire"
```

**Declared in:** [nixos/modules/services/audio/squeezelite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/squeezelite.nix)
