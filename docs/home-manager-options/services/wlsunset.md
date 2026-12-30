---
title: "services.wlsunset"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/wlsunset.html"
license: "MIT"
options: 12
---

# services.wlsunset

## `services.wlsunset.enable`

Whether to enable wlsunset.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.package`

The wlsunset package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wlsunset
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.duration`

The duration for the easing (in seconds). Cannot be used when latitude and longitude are set.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Example:**

```nix
1800
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.gamma`

Gamma value to use.

**Type:** `string or floating point number or signed integer`

**Default:**

```nix
1.0
```

**Example:**

```nix
0.6
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.latitude`

Your current latitude, between `-90.0` and `90.0`.

**Type:** `null or string or floating point number or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
-74.3
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.longitude`

Your current longitude, between `-180.0` and `180.0`.

**Type:** `null or string or floating point number or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
12.5
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.output`

Name of output to use, by default all outputs are used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.sunrise`

The time when the sun rises (in 24 hour format).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"06:30"
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.sunset`

The time when the sun sets (in 24 hour format).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"18:00"
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.temperature.day`

Colour temperature to use during the day, in Kelvin (K). This value must be greater than `temperature.night`.

**Type:** `signed integer`

**Default:**

```nix
6500
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)

## `services.wlsunset.temperature.night`

Colour temperature to use during the night, in Kelvin (K). This value must be smaller than `temperature.day`.

**Type:** `signed integer`

**Default:**

```nix
4000
```

**Declared in:** [home-manager/modules/services/wlsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wlsunset.nix)
