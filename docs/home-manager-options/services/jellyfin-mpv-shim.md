---
title: "services.jellyfin-mpv-shim"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/jellyfin-mpv-shim.html"
license: "MIT"
options: 5
---

# services.jellyfin-mpv-shim

## `services.jellyfin-mpv-shim.enable`

Whether to enable Jellyfin mpv shim.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/jellyfin-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jellyfin-mpv-shim.nix)

## `services.jellyfin-mpv-shim.package`

The jellyfin-mpv-shim package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jellyfin-mpv-shim
```

**Declared in:** [home-manager/modules/services/jellyfin-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jellyfin-mpv-shim.nix)

## `services.jellyfin-mpv-shim.mpvBindings`

mpv input bindings to use for jellyfin-mpv-shim. If null, jellyfin-mpv-shim will use its default input configuration.

**Type:** `null or (attribute set of string)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  WHEEL_DOWN = "seek -10";
  WHEEL_UP = "seek 10";
}
```

**Declared in:** [home-manager/modules/services/jellyfin-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jellyfin-mpv-shim.nix)

## `services.jellyfin-mpv-shim.mpvConfig`

mpv configuration options to use for jellyfin-mpv-shim. If null, jellyfin-mpv-shim will use its default mpv configuration.

**Type:** `null or (attribute set of (string or signed integer or boolean or floating point number))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  force-window = true;
  profile = "gpu-hq";
}
```

**Declared in:** [home-manager/modules/services/jellyfin-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jellyfin-mpv-shim.nix)

## `services.jellyfin-mpv-shim.settings`

Configuration written to `$XDG_CONFIG_HOME/jellyfin-mpv-shim/conf.json`. See <https://github.com/jellyfin/jellyfin-mpv-shim#configuration> for the configuration documentation.

Changed settings trigger a service restart when automatic systemd service switching is enabled. A running shim can write its old in-memory settings back between the merge and restart. Stop it before switching and start it afterward to avoid this window. If [`systemd.user.startServices`](../systemd.md#systemduserstartservices) is `false` or `"suggest"`, restart the shim manually to load changed settings.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  allow_transcode_to_h265 = false;
  always_transcode = false;
  audio_output = "hdmi";
  auto_play = true;
  fullscreen = true;
  player_name = "mpv-shim";
}
```

**Declared in:** [home-manager/modules/services/jellyfin-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jellyfin-mpv-shim.nix)
