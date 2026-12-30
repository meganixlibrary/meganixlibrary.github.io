---
title: "services.mpd-discord-rpc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mpd-discord-rpc.html"
license: "MIT"
options: 3
---

# services.mpd-discord-rpc

## `services.mpd-discord-rpc.enable`

Whether to enable the mpd-discord-rpc service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpd-discord-rpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-discord-rpc.nix)

## `services.mpd-discord-rpc.package`

The mpd-discord-rpc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mpd-discord-rpc
```

**Declared in:** [home-manager/modules/services/mpd-discord-rpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-discord-rpc.nix)

## `services.mpd-discord-rpc.settings`

Configuration included in `config.toml`. For available options see <https://github.com/JakeStanger/mpd-discord-rpc#configuration>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  format = {
    details = "$title";
    state = "On $album by $artist";
  };
  hosts = [
    "localhost:6600"
  ];
}
```

**Declared in:** [home-manager/modules/services/mpd-discord-rpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-discord-rpc.nix)
