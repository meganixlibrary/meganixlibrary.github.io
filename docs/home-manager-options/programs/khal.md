---
title: "programs.khal"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/khal.html"
license: "MIT"
options: 14
---

# programs.khal

## `programs.khal.enable`

Whether to enable khal, a CLI calendar application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.package`

The khal package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.khal
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale`

khal locale settings.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.dateformat`

khal will display and understand all dates in this format.

Format strings are for Python `strftime`, similarly to `strftime(3)`.

**Type:** `string`

**Default:**

```nix
"%x"
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.datetimeformat`

khal will display and understand all datetimes in this format.

Format strings are for Python `strftime`, similarly to `strftime(3)`.

**Type:** `string`

**Default:**

```nix
"%c"
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.default_timezone`

Default for new events or if khal does not understand the timezone in an ical file. If `null`, the timezone of your computer will be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.firstweekday`

The first day of the week, where Monday is 0 and Sunday is 6.

**Type:** `integer between 0 and 6 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.local_timezone`

khal will show all times in this timezone. If `null`, the timezone of your computer will be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.longdateformat`

khal will display and understand all dates in this format. It should contain a year (e.g. `%Y`).

Format strings are for Python `strftime`, similarly to `strftime(3)`.

**Type:** `string`

**Default:**

```nix
"%x"
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.longdatetimeformat`

khal will display and understand all datetimes in this format. It should contain a year (e.g. `%Y`).

Format strings are for Python `strftime`, similarly to `strftime(3)`.

**Type:** `string`

**Default:**

```nix
"%c"
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.timeformat`

khal will display and understand all times in this format.

Format strings are for Python `strftime`, similarly to `strftime(3)`.

**Type:** `string`

**Default:**

```nix
"%X"
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.unicode_symbols`

By default khal uses some Unicode symbols (as in "non-ASCII") as indicators for things like repeating events. If your font, encoding etc. does not support those symbols, set this to false (this will enable ASCII-based replacements).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.locale.weeknumbers`

Enable week numbers in calendar and interactive (ikhal) mode. As those are ISO week numbers, they only work properly if `firstweekday` is set to 0.

**Type:** `one of "off", "left", "right"`

**Default:**

```nix
"off"
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)

## `programs.khal.settings`

Configuration options to add to the various sections in the configuration file.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default = {
    default_calendar = "Calendar";
    timedelta = "5d";
  };
  view = {
    agenda_event_format = "{calendar-color}{cancelled}{start-end-time-style} {title}{repeat-symbol}{reset}";
  };
}
```

**Declared in:** [home-manager/modules/programs/khal](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khal)
