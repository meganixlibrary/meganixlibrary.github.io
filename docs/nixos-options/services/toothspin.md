---
title: "services.toothspin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.toothspin"
license: "MIT"
options: 8
---

# services.toothspin

## `services.toothspin.enable`

Whether to enable ToothSpin Bluetooth audio input.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/toothspin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/toothspin.nix)

## `services.toothspin.package`

The toothspin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.toothspin
```

**Declared in:** [nixos/modules/services/audio/toothspin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/toothspin.nix)

## `services.toothspin.bluetoothName`

Bluetooth device name to advertise.

**Type:** `string`

**Default:**

```nix
"ToothSpin"
```

**Declared in:** [nixos/modules/services/audio/toothspin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/toothspin.nix)

## `services.toothspin.environmentFile`

Path to an environment file, as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html), Use this for secrets such as `MA_TOKEN`. See <https://github.com/eknoes/toothspin/blob/main/README.md#configuration> for a full list of environment variables.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/toothspin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/toothspin.nix)

## `services.toothspin.group`

Primary group for the ToothSpin service user.

**Type:** `string`

**Default:**

```nix
"toothspin"
```

**Declared in:** [nixos/modules/services/audio/toothspin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/toothspin.nix)

## `services.toothspin.musicAssistantUrl`

URL of the Music Assistant server. When this is null, mDNS is used to discover Music Assistant.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/toothspin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/toothspin.nix)

## `services.toothspin.user`

User account under which ToothSpin runs.

**Type:** `string`

**Default:**

```nix
"toothspin"
```

**Declared in:** [nixos/modules/services/audio/toothspin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/toothspin.nix)

## `services.toothspin.webPort`

TCP port for the ToothSpin web interface.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/audio/toothspin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/toothspin.nix)
