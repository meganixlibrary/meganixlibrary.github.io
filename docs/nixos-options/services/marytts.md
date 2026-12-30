---
title: "services.marytts"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.marytts"
license: "MIT"
options: 8
---

# services.marytts

## `services.marytts.enable`

Whether to enable MaryTTS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/marytts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/marytts.nix)

## `services.marytts.package`

The marytts package to use.

**Type:** `package`

**Default:**

```nix
pkgs.marytts
```

**Declared in:** [nixos/modules/services/audio/marytts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/marytts.nix)

## `services.marytts.basePath`

The base path in which MaryTTS runs.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/marytts"
```

**Declared in:** [nixos/modules/services/audio/marytts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/marytts.nix)

## `services.marytts.openFirewall`

Whether to open the port in the firewall for MaryTTS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/marytts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/marytts.nix)

## `services.marytts.port`

Port to bind the MaryTTS server to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
59125
```

**Declared in:** [nixos/modules/services/audio/marytts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/marytts.nix)

## `services.marytts.settings`

Settings for MaryTTS.

See the [default settings](https://github.com/marytts/marytts/blob/master/marytts-runtime/conf/marybase.config) for a list of possible keys.

**Type:** `open submodule of attribute set of (string, package, bool, int or float)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/audio/marytts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/marytts.nix)

## `services.marytts.userDictionaries`

Paths to the user dictionary files for MaryTTS.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (pkgs.writeTextFile {
    name = "userdict-en_US";
    destination = "/userdict-en_US.txt";
    text = ''
      Nixpkgs | n I k s - ' p { - k @ - dZ @ s
    '';
  })
]
```

**Declared in:** [nixos/modules/services/audio/marytts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/marytts.nix)

## `services.marytts.voices`

Paths to the JAR files that contain additional voices for MaryTTS.

Voices are automatically detected by MaryTTS, so there is no need to alter your config to make use of new voices.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (pkgs.fetchzip {
    url = "https://github.com/marytts/voice-bits1-hsmm/releases/download/v5.2/voice-bits1-hsmm-5.2.zip";
    hash = "sha256-1nK+qZxjumMev7z5lgKr660NCKH5FDwvZ9sw/YYYeaA=";
  })
]
```

**Declared in:** [nixos/modules/services/audio/marytts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/marytts.nix)
