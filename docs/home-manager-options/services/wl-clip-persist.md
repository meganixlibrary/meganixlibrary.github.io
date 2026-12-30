---
title: "services.wl-clip-persist"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/wl-clip-persist.html"
license: "MIT"
options: 5
---

# services.wl-clip-persist

## `services.wl-clip-persist.enable`

Whether to enable wl-clip-persist, a Wayland clipboard persistence tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wl-clip-persist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wl-clip-persist.nix)

## `services.wl-clip-persist.package`

The wl-clip-persist package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wl-clip-persist
```

**Declared in:** [home-manager/modules/services/wl-clip-persist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wl-clip-persist.nix)

## `services.wl-clip-persist.clipboardType`

The clipboard type to persist.

- `regular`: Persist the regular clipboard only (recommended).
- `primary`: Persist the primary selection only.
- `both`: Persist both regular and primary clipboards.

Note: Operating on the primary clipboard may have unintended side effects for some applications.

**Type:** `one of "regular", "primary", "both"`

**Default:**

```nix
"regular"
```

**Declared in:** [home-manager/modules/services/wl-clip-persist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wl-clip-persist.nix)

## `services.wl-clip-persist.extraOptions`

Extra command-line arguments to pass to wl-clip-persist.

Available options include:

- `--write-timeout <ms>`: Timeout for writing clipboard data (default: 3000).
- `--ignore-event-on-error`: Only handle events without errors.
- `--all-mime-type-regex <regex>`: Filter events by MIME type regex.
- `--selection-size-limit <bytes>`: Limit clipboard data size.
- `--reconnect-tries <n>`: Number of reconnection attempts.
- `--reconnect-delay <ms>`: Delay between reconnect attempts (default: 100).
- `--disable-timestamps`: Disable log timestamps.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--write-timeout"
  "1000"
  "--ignore-event-on-error"
  "--all-mime-type-regex"
  "'(?i)^(?!image/).+'"
  "--selection-size-limit"
  "1048576"
]
```

**Declared in:** [home-manager/modules/services/wl-clip-persist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wl-clip-persist.nix)

## `services.wl-clip-persist.systemdTargets`

The systemd targets that will automatically start the wl-clip-persist service.

**Type:** `(list of string) or string`

**Default:**

```nix
[ config.wayland.systemd.target ]
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/services/wl-clip-persist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wl-clip-persist.nix)
