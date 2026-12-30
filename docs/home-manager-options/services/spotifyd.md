---
title: "services.spotifyd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/spotifyd.html"
license: "MIT"
options: 3
---

# services.spotifyd

## `services.spotifyd.enable`

Whether to enable SpotifyD connect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/spotifyd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/spotifyd.nix)

## `services.spotifyd.package`

The spotifyd package to use. Can be used to specify extensions.

**Type:** `package`

**Default:**

```nix
pkgs.spotifyd
```

**Example:**

```nix
(pkgs.spotifyd.override { withKeyring = true; })
```

**Declared in:** [home-manager/modules/services/spotifyd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/spotifyd.nix)

## `services.spotifyd.settings`

Configuration for spotifyd

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  global = {
    device_name = "nix";
    password = "foo";
    username = "Alex";
  };
}
```

**Declared in:** [home-manager/modules/services/spotifyd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/spotifyd.nix)
