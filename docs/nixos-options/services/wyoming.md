---
title: "services.wyoming"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wyoming"
license: "MIT"
options: 50
---

# services.wyoming

## `services.wyoming.faster-whisper.package`

The wyoming-faster-whisper package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wyoming-faster-whisper
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers`

Attribute set of wyoming-faster-whisper instances to spawn.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.enable`

Whether to enable Wyoming faster-whisper server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.beamSize`

The number of beams to use in beam search.

The default (`0`) will use 1 beam on ARM systems (assumes an ARM SBC) and 5 everywhere else.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.device`

Determines the platform faster-whisper is run on. CPU works everywhere, CUDA requires a compatible NVIDIA GPU.

**Type:** `one of "cpu", "cuda", "auto"`

**Default:**

```nix
"cpu"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.extraArgs`

Extra arguments to pass to the server commandline.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.initialPrompt`

Optional text to provide as a prompt for the first window. This can be used to provide, or "prompt-engineer" a context for transcription, e.g. custom vocabularies or proper nouns to make it more likely to predict those word correctly.

Only supported when the `sttLibrary` is `faster-whisper`. Not supported with Distill whisper models.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
''
  The following conversation takes place in the universe of
  Wizard of Oz. Key terms include 'Yellow Brick Road' (the path
  to follow), 'Emerald City' (the ultimate goal), and 'Ruby
  Slippers' (the magical tools to succeed). Keep these in mind as
  they guide the journey.
''
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.language`

The language used to to parse words and sentences.

**Type:** `one of "auto", "af", "am", "ar", "as", "az", "ba", "be", "bg", "bn", "bo", "br", "bs", "ca", "cs", "cy", "da", "de", "el", "en", "es", "et", "eu", "fa", "fi", "fo", "fr", "gl", "gu", "ha", "haw", "he", "hi", "hr", "ht", "hu", "hy", "id", "is", "it", "ja", "jw", "ka", "kk", "km", "kn", "ko", "la", "lb", "ln", "lo", "lt", "lv", "mg", "mi", "mk", "ml", "mn", "mr", "ms", "mt", "my", "ne", "nl", "nn", "no", "oc", "pa", "pl", "ps", "pt", "ro", "ru", "sa", "sd", "si", "sk", "sl", "sn", "so", "sq", "sr", "su", "sv", "sw", "ta", "te", "tg", "th", "tk", "tl", "tr", "tt", "uk", "ur", "uz", "vi", "yi", "yue", "yo", "zh"`

**Example:**

```nix
"en"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.model`

Name of the voice model to use. Can also be a HuggingFace model ID or a path to a custom model directory.

When set to `auto` picks a default based on the `language`,

With `sttLibrary` set to `transformers`, a HuggingFace transformers Whisper model ID from HuggingFace like `openai/whisper-tiny` or `openai/whisper-base` must be used.

Compressed models (`int8`) are slightly less accurate, but smaller and faster. Distilled models are uncompressed and faster and smaller than non-distilled models.

Available models for faster-whisper:

- `tiny-int8` (compressed)
- `tiny`
- `tiny.en` (English only)
- `base-int8` (compressed)
- `base`
- `base.en` (English only)
- `small-int8` (compressed)
- `distil-small.en` (distilled, English only)
- `small`
- `small.en` (English only)
- `medium-int8` (compressed)
- `distil-medium.en` (distilled, English only)
- `medium`
- `medium.en` (English only)
- `large`
- `large-v1`
- `distil-large-v2` (distilled, English only)
- `large-v2`
- `distil-large-v3` (distilled, English only)
- `large-v3`
- `turbo` (faster than large-v3)

**Type:** `string`

**Default:**

```nix
"auto"
```

**Example:**

```nix
"sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.sttLibrary`

Library used for speech-to-text process.

When set to `auto` picks a default based on the `language`.

**Type:** `one of "auto", "faster-whisper", "funasr", "onnx-asr", "qwen3-asr", "sherpa", "transformers"`

**Default:**

```nix
"auto"
```

**Example:**

```nix
"sherpa"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.task`

Whisper task to perform.

**Type:** `one of "transcribe", "translate"`

**Default:**

```nix
"transcribe"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.uri`

URI to bind the wyoming server to.

**Type:** `string matching the pattern ^(tcp|unix)://.*$`

**Example:**

```nix
"tcp://0.0.0.0:10300"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.zeroconf.enable`

Whether to enable zeroconf discovery.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.faster-whisper.servers.<name>.zeroconf.name`

The advertised name for zeroconf discovery.

**Type:** `string`

**Default:**

```nix
"faster-whisper-‹name›"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/faster-whisper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/faster-whisper.nix)

## `services.wyoming.openwakeword.enable`

Whether to enable Wyoming protocol server for openWakeWord wake word detection system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/openwakeword.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/openwakeword.nix)

## `services.wyoming.openwakeword.package`

The wyoming-openwakeword package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wyoming-openwakeword
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/openwakeword.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/openwakeword.nix)

## `services.wyoming.openwakeword.customModelsDirectories`

Paths to directories with custom wake word models (\*.tflite model files).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/openwakeword.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/openwakeword.nix)

## `services.wyoming.openwakeword.extraArgs`

Extra arguments to pass to the server commandline.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/openwakeword.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/openwakeword.nix)

## `services.wyoming.openwakeword.refractorySeconds`

Duration in seconds before a wake word can be detected again.

**Type:** `signed integer or floating point number`

**Default:**

```nix
2
```

**Example:**

```nix
1.5
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/openwakeword.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/openwakeword.nix)

## `services.wyoming.openwakeword.threshold`

Activation threshold (0.0-1.0), where higher means fewer activations.

See trigger level for the relationship between activations and wake word detections.

**Type:** `integer or floating point number between 0.0 and 1.0 (both inclusive)`

**Default:**

```nix
0.5
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/openwakeword.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/openwakeword.nix)

## `services.wyoming.openwakeword.triggerLevel`

Number of activations before a detection is registered.

A higher trigger level means fewer detections.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/openwakeword.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/openwakeword.nix)

## `services.wyoming.openwakeword.uri`

URI to bind the wyoming server to.

**Type:** `string matching the pattern ^(tcp|unix)://.*$`

**Default:**

```nix
"tcp://0.0.0.0:10400"
```

**Example:**

```nix
"tcp://192.0.2.1:5000"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/openwakeword.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/openwakeword.nix)

## `services.wyoming.piper.package`

The wyoming-piper package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wyoming-piper
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers`

Attribute set of wyoming-piper instances to spawn.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.enable`

Whether to enable Wyoming Piper server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.extraArgs`

Extra arguments to pass to the server commandline.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.lengthScale`

Phoneme length value.

**Type:** `floating point number`

**Default:**

```nix
1.0
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.noiseScale`

Generator noise value.

**Type:** `floating point number`

**Default:**

```nix
0.667
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.noiseWidth`

Phoneme width noise value.

**Type:** `floating point number`

**Default:**

```nix
0.333
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.speaker`

ID of a specific speaker in a multi-speaker model.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.uri`

URI to bind the wyoming server to.

**Type:** `string matching the pattern ^(tcp|unix)://.*$`

**Example:**

```nix
"tcp://0.0.0.0:10200"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.useCUDA`

Whether to accelerate the underlying onnxruntime library with CUDA.

**Type:** `boolean`

**Default:**

```nix
pkgs.config.cudaSupport
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.voice`

Name of the voice model to use. See the following website for samples: https://rhasspy.github.io/piper-samples/

**Type:** `string`

**Example:**

```nix
"en-us-ryan-medium"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.zeroconf.enable`

Whether to enable zeroconf discovery.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.piper.servers.<name>.zeroconf.name`

The advertised name for zeroconf discovery.

**Type:** `string`

**Default:**

```nix
"piper-‹name›"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/piper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/piper.nix)

## `services.wyoming.satellite.enable`

Whether to enable Wyoming Satellite.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.package`

The wyoming-satellite package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wyoming-satellite
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.area`

Area to the satellite.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Kitchen"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.extraArgs`

Extra arguments to pass to the executable.

Check `wyoming-satellite --help` for possible options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.group`

Group to run wyoming-satellite under.

**Type:** `string`

**Default:**

```nix
"users"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.microphone.autoGain`

Automatic gain control in dbFS, with 31 being the loudest value. Set to 0 to disable.

**Type:** `integer between 0 and 31 (both inclusive)`

**Default:**

```nix
5
```

**Example:**

```nix
15
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.microphone.command`

Program to run for audio input.

**Type:** `string`

**Default:**

```nix
"arecord -r 16000 -c 1 -f S16_LE -t raw"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.microphone.noiseSuppression`

Noise suppression level with 4 being the maximum suppression, which may cause audio distortion. Set to 0 to disable.

**Type:** `integer between 0 and 4 (both inclusive)`

**Default:**

```nix
2
```

**Example:**

```nix
3
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.name`

Name of the satellite.

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.sound.command`

Program to run for sound output.

**Type:** `null or string`

**Default:**

```nix
"aplay -r 22050 -c 1 -f S16_LE -t raw"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.sounds.awake`

Path to audio file in WAV format to play when wake word is detected.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.sounds.done`

Path to audio file in WAV format to play when voice command recording has ended.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.uri`

URI where wyoming-satellite will bind its socket.

**Type:** `string`

**Default:**

```nix
"tcp://0.0.0.0:10700"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.user`

User to run wyoming-satellite under.

**Type:** `string`

**Example:**

```nix
"alice"
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)

## `services.wyoming.satellite.vad.enable`

Whether to enable voice activity detection.

Enabling will result in only streaming audio, when speech gets detected.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/wyoming/satellite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/wyoming/satellite.nix)
