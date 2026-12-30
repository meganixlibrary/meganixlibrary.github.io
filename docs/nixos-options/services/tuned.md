---
title: "services.tuned"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tuned"
license: "MIT"
options: 22
---

# services.tuned

## `services.tuned.enable`

Whether to enable TuneD.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.package`

The tuned package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tuned
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.ppdSettings`

Settings for TuneD's power-profiles-daemon compatibility service.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.ppdSettings.battery`

Map of PPD battery states to TuneD profiles.

**Type:** `attribute set of string`

**Default:**

```nix
{
  balanced = "balanced-battery";
}
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.ppdSettings.main`

Core configuration for power-profiles-daemon support.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.ppdSettings.main.battery_detection`

Whether to enable battery detection.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.ppdSettings.main.default`

Default PPD profile.

**Type:** `string`

**Default:**

```nix
"balanced"
```

**Example:**

```nix
"performance"
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.ppdSettings.profiles`

Map of PPD profiles to native TuneD profiles.

**Type:** `attribute set of string`

**Default:**

```nix
{
  balanced = "balanced";
  performance = "throughput-performance";
  power-saver = "powersave";
}
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.ppdSupport`

Whether to enable translation of power-profiles-daemon API calls to TuneD.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.profiles`

Profiles for TuneD. See `tuned.conf(5)` for details.

**Type:** `attribute set of (open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my-cool-profile = {
    main = {
      include = "my-other-cool-profile";
    };
    my_sysctl = {
      "net.core.rmem_default" = 262144;
      "net.core.wmem_default" = 262144;
      replace = true;
      type = "sysctl";
    };
  };
}
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.recommend`

TuneD rules for `recommend_profile`, written to `/etc/tuned/recommend.conf`.

At startup, the daemon evaluates the file in alphabetical order. The first matching entry is applied. Empty profile rules always match.

If `services.tuned.ppdSupport` is `true`, settings in `services.tuned.ppdSettings` take precedence over both the default behaviour and `services.tuned.recommend`. For example: `services.tuned.ppdSettings.main.default = "performance";` ensures the corresponding PPD profile is applied regardless of `services.tuned.recommend` setting.

If `ppdSupport` is `false`, only `services.tuned.recommend` is used; if `recommend` is empty, TuneD's default behaviour applies.

See `tuned-main.conf(5)` for more details.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
# Enable `virtual-guest` profile for VM guests
virtual-guest = {
  virt = ".+";
};

# Default to the `desktop` profile for all other systems
desktop = { };
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings`

Configuration for TuneD. See `tuned-main.conf(5)` for details.

**Type:** `open submodule of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings.daemon`

Whether to enable the use of a daemon for TuneD.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings.default_instance_priority`

Default instance (unit) priority.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings.dynamic_tuning`

Whether to enable dynamic tuning.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings.globalSection`

global section of an INI file (attrs of INI atom (null, bool, int, float or string))

**Type:** `section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

## `services.tuned.settings.profile_dirs`

Directories to search for profiles, separated by `,` or `;`.

**Type:** `string`

**Default:**

```nix
"/etc/tuned/profiles"
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings.reapply_sysctl`

Whether to enable the reapplying of global sysctls after TuneD sysctls are applied.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings.recommend_command`

Whether to enable recommend functionality.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings.sections`

attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

## `services.tuned.settings.sleep_interval`

Interval in which the TuneD daemon is waken up and checks for events (in seconds).

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)

## `services.tuned.settings.update_interval`

Update interval for dynamic tuning (in seconds).

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/hardware/tuned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tuned.nix)
