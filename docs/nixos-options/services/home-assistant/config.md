---
title: "services.home-assistant.config"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.home-assistant.config"
license: "MIT"
options: 9
part_of: "services/home-assistant.md"
---

# services.home-assistant.config

## `services.home-assistant.config`

Your `configuration.yaml` as a Nix attribute set.

YAML functions like [secrets](https://www.home-assistant.io/docs/configuration/secrets/) can be passed as a string and will be unquoted automatically.

Unless this option is explicitly set to `null` we assume your `configuration.yaml` is managed through this module and thereby overwritten on startup.

**Type:** `null or (open submodule of (YAML 1.1 value))`

**Example:**

```nix
{
  homeassistant = {
    name = "Home";
    latitude = "!secret latitude";
    longitude = "!secret longitude";
    elevation = "!secret elevation";
    unit_system = "metric";
    time_zone = "UTC";
  };
  frontend = {
    themes = "!include_dir_merge_named themes";
  };
  http = {};
  feedreader.urls = [ "https://nixos.org/blogs.xml" ];
}
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)

## `services.home-assistant.config.homeassistant.latitude`

Latitude of your location required to calculate the time the sun rises and sets.

**Type:** `null or floating point number or string`

**Default:**

```nix
null
```

**Example:**

```nix
52.3
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)

## `services.home-assistant.config.homeassistant.longitude`

Longitude of your location required to calculate the time the sun rises and sets.

**Type:** `null or floating point number or string`

**Default:**

```nix
null
```

**Example:**

```nix
4.9
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)

## `services.home-assistant.config.homeassistant.name`

Name of the location where Home Assistant is running.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Home"
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)

## `services.home-assistant.config.homeassistant.temperature_unit`

Override temperature unit set by unit_system. `C` for Celsius, `F` for Fahrenheit.

**Type:** `null or one of "C", "F"`

**Default:**

```nix
null
```

**Example:**

```nix
"C"
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)

## `services.home-assistant.config.homeassistant.time_zone`

Pick your time zone from the column TZ of Wikipedia’s [list of tz database time zones](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones).

**Type:** `null or string`

**Default:**

```nix
config.time.timeZone or null
```

**Example:**

```nix
"Europe/Amsterdam"
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)

## `services.home-assistant.config.homeassistant.unit_system`

The unit system to use. This also sets temperature_unit, Celsius for Metric and Fahrenheit for US Customary.

**Type:** `null or one of "metric", "us_customary"`

**Default:**

```nix
null
```

**Example:**

```nix
"metric"
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)

## `services.home-assistant.config.lovelace.dashboards.nixos-lovelace`

Default NixOS-managed Lovelace dashboard. Automatically populated when `lovelaceConfig` or `lovelaceConfigFile` is set.

Additional dashboards can be defined under `config.lovelace.dashboards.<name>`.

See <https://www.home-assistant.io/lovelace/dashboards/> for details.

**Type:** `null or YAML 1.1 value`

**Default:**

```nix
if cfg.lovelaceConfig != null || cfg.lovelaceConfigFile != null then {
  mode = "yaml";
  filename = "ui-lovelace.yaml";
  title = "Overview";
  icon = "mdi:view-dashboard";
  show_in_sidebar = true;
} else null
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)

## `services.home-assistant.config.lovelace.resource_mode`

Set to `"yaml"` to load Lovelace resources from YAML configuration, or `"storage"` to manage them through the UI. See <https://www.home-assistant.io/dashboards/dashboards/#resource_mode>.

Automatically set to `"yaml"` when `customLovelaceModules` is non-empty.

**Type:** `null or one of "yaml", "storage"`

**Default:**

```nix
if cfg.customLovelaceModules != [ ] then "yaml" else null
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant.nix)
