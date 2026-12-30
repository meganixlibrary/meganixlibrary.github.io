---
title: "services.watchdogd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.watchdogd"
license: "MIT"
options: 21
---

# services.watchdogd

## `services.watchdogd.enable`

Whether to enable watchdogd, an advanced system & process supervisor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.package`

The watchdogd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.watchdogd
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings`

Configuration to put in `watchdogd.conf`. See `watchdogd.conf(5)` for more details.

**Type:** `open submodule of attribute set of (boolean or signed integer or floating point number or string or attribute set of (boolean or signed integer or floating point number or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.filenr.enabled`

Whether to enable watchdogd plugin filenr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.filenr.critical`

The critical watermark level. Alert sent to log, followed by reboot or script action.

**Type:** `nonnegative integer or floating point number, meaning >=0`

**Default:**

```nix
1.0
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.filenr.interval`

Amount of seconds between every poll.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.filenr.logmark`

Whether to log current stats every poll interval.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.filenr.warning`

The high watermark level. Alert sent to log.

**Type:** `nonnegative integer or floating point number, meaning >=0`

**Default:**

```nix
0.9
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.interval`

The kick interval, i.e. how often `watchdogd(8)` should reset the WDT timer.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.loadavg.enabled`

Whether to enable watchdogd plugin loadavg.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.loadavg.critical`

The critical watermark level. Alert sent to log, followed by reboot or script action.

**Type:** `nonnegative integer or floating point number, meaning >=0`

**Default:**

```nix
2.0
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.loadavg.interval`

Amount of seconds between every poll.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.loadavg.logmark`

Whether to log current stats every poll interval.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.loadavg.warning`

The high watermark level. Alert sent to log.

**Type:** `nonnegative integer or floating point number, meaning >=0`

**Default:**

```nix
1.0
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.meminfo.enabled`

Whether to enable watchdogd plugin meminfo.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.meminfo.critical`

The critical watermark level. Alert sent to log, followed by reboot or script action.

**Type:** `nonnegative integer or floating point number, meaning >=0`

**Default:**

```nix
0.95
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.meminfo.interval`

Amount of seconds between every poll.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.meminfo.logmark`

Whether to log current stats every poll interval.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.meminfo.warning`

The high watermark level. Alert sent to log.

**Type:** `nonnegative integer or floating point number, meaning >=0`

**Default:**

```nix
0.9
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.safe-exit`

With `safeExit` enabled, the daemon will ask the driver to disable the WDT before exiting. However, some WDT drivers (or hardware) may not support this.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)

## `services.watchdogd.settings.timeout`

The WDT timeout before reset.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
15
```

**Declared in:** [nixos/modules/services/monitoring/watchdogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/watchdogd.nix)
