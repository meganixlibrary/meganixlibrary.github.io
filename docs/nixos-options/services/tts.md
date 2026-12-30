---
title: "services.tts"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tts"
license: "MIT"
options: 6
---

# services.tts

## `services.tts.servers`

TTS server instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  english = {
    port = 5300;
    model = "tts_models/en/ljspeech/tacotron2-DDC";
  };
  german = {
    port = 5301;
    model = "tts_models/de/thorsten/tacotron2-DDC";
  };
  dutch = {
    port = 5302;
    model = "tts_models/nl/mai/tacotron2-DDC";
  };
}
```

**Declared in:** [nixos/modules/services/audio/tts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/tts.nix)

## `services.tts.servers.<name>.enable`

Whether to enable Coqui TTS server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/tts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/tts.nix)

## `services.tts.servers.<name>.extraArgs`

Extra arguments to pass to the server commandline.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/audio/tts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/tts.nix)

## `services.tts.servers.<name>.model`

Name of the model to download and use for speech synthesis.

Check `tts-server --list_models` for possible values.

Set to `null` to use a custom model.

**Type:** `null or string`

**Default:**

```nix
"tts_models/en/ljspeech/tacotron2-DDC"
```

**Example:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/tts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/tts.nix)

## `services.tts.servers.<name>.port`

Port to bind the TTS server to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
5000
```

**Declared in:** [nixos/modules/services/audio/tts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/tts.nix)

## `services.tts.servers.<name>.useCuda`

Whether to offload computation onto a CUDA compatible GPU.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/tts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/tts.nix)
