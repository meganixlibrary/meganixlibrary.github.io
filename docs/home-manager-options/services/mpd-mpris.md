---
title: "services.mpd-mpris"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mpd-mpris.html"
license: "MIT"
options: 9
---

# services.mpd-mpris

## `services.mpd-mpris.enable`

Whether to enable mpd-mpris: An implementation of the MPRIS protocol for MPD.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)

## `services.mpd-mpris.package`

The mpd-mpris package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mpd-mpris
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)

## `services.mpd-mpris.settings`

Options to be set on the command line.

These options are written to the world-readable Nix store as part of the systemd unit, so avoid setting the MPD password with `pwd` here. Use [`services.mpd-mpris.settings.pwd-file`](#servicesmpd-mprissettingspwd-file) instead, which mpd-mpris reads when it starts.

**Type:** `open submodule of attribute set of (null or boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  instance-name = "desktop";
  port = 9876;
  pwd-file = "/home/me/passwords/mpd";
}
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)

## `services.mpd-mpris.settings.host`

The address where MPD is listening for connections.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"192.168.1.1"
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)

## `services.mpd-mpris.settings.instance-name`

Name of the MPRIS instance. Leave at `null` to set the `-no-instance` flag.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)

## `services.mpd-mpris.settings.network`

The network used to dial to the MPD server. Check <https://golang.org/pkg/net/#Dial> for available values (most common are "tcp" and "unix")

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)

## `services.mpd-mpris.settings.no-instance`

Whether to pass the `-no-instance` flag. Automatically enabled if `instance-name` is not set.

**Type:** `null or boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)

## `services.mpd-mpris.settings.port`

The port number where MPD is listening for connections.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)

## `services.mpd-mpris.settings.pwd-file`

Path to a file containing the password to connect to MPD.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/mpd"
```

**Declared in:** [home-manager/modules/services/mpd-mpris.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd-mpris.nix)
