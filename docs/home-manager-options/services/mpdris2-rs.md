---
title: "services.mpdris2-rs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mpdris2-rs.html"
license: "MIT"
options: 9
---

# services.mpdris2-rs

## `services.mpdris2-rs.enable`

Whether to enable mpdris2-rs, A lightweight implementation of MPD to D-Bus bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)

## `services.mpdris2-rs.package`

The mpdris2-rs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mpdris2-rs
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)

## `services.mpdris2-rs.host`

hostname + port, or UNIX socket path of MPD server, similar to what `mpc` takes

- if not configured, `MPD_HOST` will be used
- if `MPD_HOST` is not set either, `localhost:6600` is the default
- UNIX socket path has to be absolute
- Abstract sockets are supported on Linux (socket path that starts with `@`, e.g., `@mpd_socket`)

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"192.168.1.1"
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)

## `services.mpdris2-rs.notifications.enable`

Whether to enable song change notifications.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)

## `services.mpdris2-rs.notifications.body`

Templating for the notification body.

See <https://github.com/szclsya/mpdris2-rs?tab=readme-ov-file#configuration> for available variables.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"%title% (%elapsed%/%duration%)"
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)

## `services.mpdris2-rs.notifications.bodyPaused`

Templating for the notification body (when paused).

See <https://github.com/szclsya/mpdris2-rs?tab=readme-ov-file#configuration> for available variables.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"%title% (%elapsed%/%duration%)"
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)

## `services.mpdris2-rs.notifications.summary`

Templating for the notification summary.

See <https://github.com/szclsya/mpdris2-rs?tab=readme-ov-file#configuration> for available variables.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"%artist% - %album%"
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)

## `services.mpdris2-rs.notifications.summaryPaused`

Templating for the notification summary (when paused).

See <https://github.com/szclsya/mpdris2-rs?tab=readme-ov-file#configuration> for available variables.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"%artist% - %album%"
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)

## `services.mpdris2-rs.notifications.timeout`

notification timeout (default 5 secs)

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
10.0
```

**Declared in:** [home-manager/modules/services/mpdris2-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2-rs.nix)
