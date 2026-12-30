---
title: "services.fluidsynth"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/fluidsynth.html"
license: "MIT"
options: 5
---

# services.fluidsynth

## `services.fluidsynth.enable`

Whether to enable fluidsynth midi synthesizer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/fluidsynth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fluidsynth.nix)

## `services.fluidsynth.package`

The fluidsynth package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fluidsynth
```

**Declared in:** [home-manager/modules/services/fluidsynth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fluidsynth.nix)

## `services.fluidsynth.extraOptions`

Extra arguments, added verbatim to the fluidsynth command. See `fluidsynth.conf(1)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--sample-rate 96000"
]
```

**Declared in:** [home-manager/modules/services/fluidsynth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fluidsynth.nix)

## `services.fluidsynth.soundFont`

The soundfont file to use, in SoundFont 2 format.

**Type:** `absolute path`

**Default:**

```nix
"${pkgs.soundfont-fluid}/share/soundfonts/FluidR3_GM2-2.sf2";
```

**Declared in:** [home-manager/modules/services/fluidsynth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fluidsynth.nix)

## `services.fluidsynth.soundService`

The systemd sound service to depend on.

**Type:** `one of "jack", "pipewire-pulse", "pulseaudio"`

**Default:**

```nix
"pulseaudio"
```

**Example:**

```nix
"pipewire-pulse"
```

**Declared in:** [home-manager/modules/services/fluidsynth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fluidsynth.nix)
