---
title: "services.gammastep"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/gammastep.html"
license: "MIT"
options: 12
---

# services.gammastep

## `services.gammastep.enable`

Whether to enable Gammastep.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.enableVerboseLogging`

Whether to enable verbose service logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.package`

Gammastep derivation to use.

**Type:** `package`

**Default:**

```nix
pkgs.gammastep
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.dawnTime`

Set the time interval of dawn manually. The times must be specified as HH:MM in 24-hour format.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"6:00-7:45"
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.duskTime`

Set the time interval of dusk manually. The times must be specified as HH:MM in 24-hour format.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"18:35-20:15"
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.latitude`

Your current latitude, between `-90.0` and `90.0`. Must be provided along with longitude.

**Type:** `null or string or floating point number`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.longitude`

Your current longitude, between `-180.0` and `180.0`. Must be provided along with latitude.

**Type:** `null or string or floating point number`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.provider`

The location provider to use for determining your location. If set to `manual` you must also provide latitude/longitude. If set to `geoclue2`, you must also enable the global geoclue2 service.

**Type:** `one of "manual", "geoclue2"`

**Default:**

```nix
"manual"
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.settings`

The configuration to pass to Gammastep. Available options for Gammastep described in `gammastep(1)`.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general = {
    adjustment-method = "randr";
  };
  randr = {
    screen = 0;
  };
};
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.temperature.day`

Colour temperature to use during the day, between `1000` and `25000` K.

**Type:** `signed integer`

**Default:**

```nix
5500
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.temperature.night`

Colour temperature to use at night, between `1000` and `25000` K.

**Type:** `signed integer`

**Default:**

```nix
3700
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)

## `services.gammastep.tray`

Start the gammastep-indicator tray applet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/redshift-gammastep/gammastep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/redshift-gammastep/gammastep.nix)
