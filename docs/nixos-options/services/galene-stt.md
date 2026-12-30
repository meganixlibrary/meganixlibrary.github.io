---
title: "services.galene-stt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.galene-stt"
license: "MIT"
options: 17
---

# services.galene-stt

## `services.galene-stt.enable`

Whether to enable Galene Speech-to-Text bot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.package`

The galene-stt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.galene-stt
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.caption`

Whether to display inferred text as captions in the Galene room. Requires the user in Galene to have the 'caption' permission. Note that if both `caption` and `chat` are true, `caption` takes precedence upstream.

**Type:** `boolean`

**Default:**

```nix
!config.services.galene-stt.chat
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.chat`

Whether to display inferred text as chat messages in the Galene room. Requires the user in Galene to have the 'message' permission.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.debug`

Whether to enable protocol debug logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.extraArgs`

Extra command-line arguments passed to galene-stt.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.gpu`

Whether to run inference on GPU if possible.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.groupUrl`

URL of the Galene group to connect to.

**Type:** `string`

**Example:**

```nix
"https://galene.example.org:8443/group/public/"
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.insecure`

Whether to skip server certificate verification.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.keepSilence`

Whether to pass silence segments to the engine instead of discarding them.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.language`

Language of input, or 'auto' for autodetection.

**Type:** `string`

**Default:**

```nix
"en"
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.model`

Path to the whisper.cpp model file (GGML format). Upstream recommends at least the 'medium' model for useful real-time transcription.

**Type:** `absolute path`

**Example:**

```nix
"/var/lib/whisper/ggml-medium.bin"
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.passwordFile`

File containing the password for login.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/stt-password"
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.silence`

Maximum volume required to start a new phrase (default: 0.07).

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
0.07
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.silenceTime`

Seconds of silence required to start a new phrase (default: 0.3).

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
0.3
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.translate`

Whether to translate foreign languages into English.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)

## `services.galene-stt.username`

Username to use for login. The user must exist in the Galene group with the 'caption' permission (or 'message' permission if `chat` is enabled).

**Type:** `string`

**Default:**

```nix
"speech-to-text"
```

**Declared in:** [nixos/modules/services/web-apps/galene-stt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene-stt.nix)
