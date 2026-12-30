---
title: "hardware.alsa"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.alsa"
license: "MIT"
options: 18
---

# hardware.alsa

## `hardware.alsa.enable`

Whether to set up the user space part of the Advanced Linux Sound Architecture (ALSA)

> **Warning:** Enable this option only if you want to use ALSA as your main sound system, not if you're using a sound server (e.g. PulseAudio or Pipewire).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.enableBluetooth`

Whether to enable Bluetooth audio support via BlueALSA.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.enableOSSEmulation`

Whether to enable the OSS emulation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.enablePersistence`

Whether to enable ALSA sound card state saving on shutdown. This is generally not necessary if you're using an external sound server.

**Type:** `boolean`

**Default:**

```nix
config.hardware.alsa.enable
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.enableRecorder`

Whether to set up a loopback device that continuously records and allows to play back audio from the computer.

The loopback device is named `pcm.recorder`, audio can be saved by capturing from this device as with any microphone.

> **Note:** By default the output is duplicated to the recorder assuming stereo audio, for a more complex layout you have to override the pcm.splitter device using `hardware.alsa.config`. See the generated /etc/asound.conf for its definition.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.cardAliases`

Assign custom names and reorder the sound cards.

> **Note:** You can find the card ids by looking at `/proc/asound/cards`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  soundchip = { driver = "snd_intel_hda"; id = 0; };
  videocard = { driver = "snd_intel_hda"; id = 1; };
  usb       = { driver = "snd_usb_audio"; id = 2; };
}
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.cardAliases.<name>.driver`

Name of the kernel module that provides the card.

**Type:** `string`

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.cardAliases.<name>.id`

The ID of the sound card

**Type:** `signed integer`

**Default:**

```nix
"default"
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.config`

The content of the system-wide ALSA configuration (/etc/asound.conf).

Documentation of the configuration language and examples can be found in the unofficial ALSA wiki: <https://alsa.opensrc.org/Asoundrc>

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
# Send audio to a remote host via SSH
pcm.remote {
  @args [ HOSTNAME ]
  @args.HOSTNAME { type string }
  type file
  format raw
  slave.pcm pcm.null
  file {
    @func concat
    strings [
      "| ${lib.getExec pkgs.openssh} -C "
      $HOSTNAME
      " aplay -f %f -c %c -r %r -"
    ]
  }
}
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.controls`

Virtual volume controls (softvols) to add to a sound card. These can be used to control the volume of specific applications or a digital output device (HDMI video card).

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  firefox = { device = "front"; maxVolume = -25.0; };
  mpv     = { device = "front"; maxVolume = -25.0; };
  # and run programs with `env ALSA_AUDIO_OUT=<name>`
}
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.controls.<name>.card`

Name of the PCM card to control (slave).

**Type:** `string`

**Default:**

```nix
"default"
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.controls.<name>.device`

Name of the PCM device to control (slave).

**Type:** `string`

**Default:**

```nix
"default"
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.controls.<name>.maxVolume`

The maximum volume in dB.

**Type:** `floating point number`

**Default:**

```nix
0.0
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.controls.<name>.name`

Name of the control, as it appears in `alsamixer`. If null it will be the same as the softvol device name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.defaultDevice.capture`

The default capture device (i.e. microphone). Leave empty to let ALSA pick the default automatically.

> **Note:** The device can be changed at runtime by setting the ALSA_AUDIO_IN environment variables (but only before starting a program).

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"dsnoop:CARD=0,DEV=2"
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.defaultDevice.playback`

The default playback device. Leave empty to let ALSA pick the default automatically.

> **Note:** The device can be changed at runtime by setting the ALSA_AUDIO_OUT environment variables (but only before starting a program).

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"dmix:CARD=1,DEV=0"
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.deviceAliases`

Assign custom names to sound cards.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  hdmi1 = "hw:CARD=videocard,DEV=5";
  hdmi2 = "hw:CARD=videocard,DEV=6";
}
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)

## `hardware.alsa.plugins`

List of ALSA plugins to be added to the search path.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.bluez-alsa ]
```

**Declared in:** [nixos/modules/services/audio/alsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/alsa.nix)
