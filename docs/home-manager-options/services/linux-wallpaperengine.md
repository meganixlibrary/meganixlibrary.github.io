---
title: "services.linux-wallpaperengine"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/linux-wallpaperengine.html"
license: "MIT"
options: 16
---

# services.linux-wallpaperengine

## `services.linux-wallpaperengine.enable`

Whether to enable linux-wallpaperengine, an implementation of Wallpaper Engine functionality.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.package`

The linux-wallpaperengine package to use.

**Type:** `package`

**Default:**

```nix
pkgs.linux-wallpaperengine
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.assetsPath`

Path to the assets directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"~/.local/share/Steam/steamapps/common/wallpaper_engine/assets"
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.audio.automute`

Automutes when another app is playing sound.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.audio.processing`

Enables audio processing for wallpapers.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.audio.silent`

Mutes sound of all wallpapers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.audio.volume`

Volume of all wallpapers

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.extraOptions`

Extra arguments to pass to the linux-wallpaperengine command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-fullscreen-pause"
  "--disable-particles"
]
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.fps`

Limits the FPS to the given number.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.wallpapers`

Define wallpapers.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.wallpapers.*.clamp`

Clamping mode for this wallpaper.

**Type:** `null or one of "clamp", "border", "repeat"`

**Default:**

```nix
config.services.linux-wallpaperengine.clamping
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.wallpapers.*.extraOptions`

Extra arguments to pass to the linux-wallpaperengine command for this wallpaper.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--scaling fill"
  "--fps 12"
]
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.wallpapers.*.monitor`

Which monitor to display the wallpaper.

**Type:** `string`

**Example:**

```nix
"HDMI-A-1"
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.wallpapers.*.playlist`

Name of a playlist in Wallpaper Engine's `config.json`. Do not set alongside `wallpaper`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My Playlist"
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.wallpapers.*.scaling`

Scaling mode for this wallpaper.

**Type:** `null or one of "stretch", "fit", "fill", "default"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)

## `services.linux-wallpaperengine.wallpapers.*.wallpaper`

Wallpaper to be used. Can be Steam Workshop ID or path to the background folder. Do not set alongside `playlist`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"3527223773"
```

**Declared in:** [home-manager/modules/services/linux-wallpaperengine.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/linux-wallpaperengine.nix)
