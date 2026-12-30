---
title: "time"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=time"
license: "MIT"
options: 2
---

# time

## `time.hardwareClockInLocalTime`

If set, keep the hardware clock in local time instead of UTC.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/config/locale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/locale.nix)

## `time.timeZone`

The time zone used when displaying times and dates. See <https://en.wikipedia.org/wiki/List_of_tz_database_time_zones> for a comprehensive list of possible values for this setting.

If null, the timezone will default to UTC and can be set imperatively using timedatectl.

**Type:** `null or string without spaces`

**Default:**

```nix
null
```

**Example:**

```nix
"America/New_York"
```

**Declared in:** [nixos/modules/config/locale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/locale.nix)
