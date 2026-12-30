---
title: "services.wayvnc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/wayvnc.html"
license: "MIT"
options: 7
---

# services.wayvnc

## `services.wayvnc.enable`

Whether to enable wayvnc VNC server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wayvnc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayvnc.nix)

## `services.wayvnc.package`

The wayvnc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wayvnc
```

**Declared in:** [home-manager/modules/services/wayvnc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayvnc.nix)

## `services.wayvnc.autoStart`

Whether to enable autostarting of wayvnc.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wayvnc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayvnc.nix)

## `services.wayvnc.settings`

See CONFIGURATION section in `wayvnc(1)`.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  address = "0.0.0.0";
  port = 5901;
}
```

**Declared in:** [home-manager/modules/services/wayvnc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayvnc.nix)

## `services.wayvnc.settings.address`

The address to which the server shall bind, e.g. 0.0.0.0 or localhost.

**Type:** `string`

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [home-manager/modules/services/wayvnc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayvnc.nix)

## `services.wayvnc.settings.port`

The port to which the server shall bind.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
5901
```

**Declared in:** [home-manager/modules/services/wayvnc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayvnc.nix)

## `services.wayvnc.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Declared in:** [home-manager/modules/services/wayvnc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayvnc.nix)
