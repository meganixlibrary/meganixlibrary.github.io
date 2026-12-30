---
title: "services.angrr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.angrr"
license: "MIT"
options: 33
---

# services.angrr

## `services.angrr.enable`

Whether to enable angrr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.enableNixGcIntegration`

Whether to enable nix-gc.service integration.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.package`

The angrr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.angrr
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.configFile`

Path to the angrr configuration file in TOML format.

If not set, the configuration generated from [`services.angrr.settings`](#servicesangrrsettings) will be used. If specified, [`services.angrr.settings`](#servicesangrrsettings) will be ignored.

**Type:** `null or absolute path`

**Default:**

```nix
"TOML file generated from {option}`services.angrr.settings`"
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.extraArgs`

Extra command-line arguments pass to angrr.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.logLevel`

Set the log level of angrr.

**Type:** `one of "off", "error", "warn", "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.period`

If set, it configures [`services.angrr.settings`](#servicesangrrsettings) to a preset that monitor .direnv, results, system, and user profiles, retaining GC roots that are younger than the specified period.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings`

Global configuration for angrr in TOML format.

**Type:** `open submodule of (TOML value)`

**Example:**

```nix
{
  profile-policies = {
    system = {
      keep-booted-system = true;
      keep-current-system = true;
      keep-latest-n = 5;
      keep-n-per-bucket = [
        {
          bucket-amount = 7;
          bucket-window = "1 day";
        }
        {
          bucket-amount = 4;
          bucket-window = "1 week";
        }
      ];
      keep-since = "14d";
      profile-paths = [
        "/nix/var/nix/profiles/system"
      ];
    };
    user = {
      enable = false;
      keep-booted-system = false;
      keep-current-system = false;
      keep-latest-n = 1;
      keep-since = "1d";
      profile-paths = [
        "~/.local/state/nix/profiles/profile"
        "/nix/var/nix/profiles/per-user/root/profile"
      ];
    };
  };
  temporary-root-policies = {
    direnv = {
      path-regex = "/\\.direnv/";
      period = "14d";
    };
    result = {
      path-regex = "/result[^/]*$";
      period = "3d";
    };
  };
}
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.owned-only`

Only monitors owned symbolic link target of GC roots.

- "auto": behaves like true for normal users, false for root.
- "true": only monitor GC roots owned by the current user.
- "false": monitor all GC roots.

**Type:** `one of "auto", "true", "false"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies`

Profile GC root policies.

**Type:** `attribute set of (open submodule of (TOML value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.enable`

Whether to enable this angrr policy.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.keep-booted-system`

Whether to keep the last booted system generation. Only useful for system profiles.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.keep-current-system`

Whether to keep the current system generation. Only useful for system profiles.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.keep-latest-n`

Keep the latest N GC roots in this profile.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.keep-n-per-bucket`

Specify a list of rules having n, bucket-window, and bucket-amount attributes.

**Type:** `list of (open submodule of (TOML value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.keep-n-per-bucket.*.bucket-amount`

The number of buckets to keep.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.keep-n-per-bucket.*.bucket-window`

The duration of the bucket window.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.keep-n-per-bucket.*.n`

Retain n generations every bucket-window duration for bucket-amount buckets.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.keep-since`

Retention period for the GC roots in this profile.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.profile-policies.<name>.profile-paths`

Paths to the Nix profile.

When angrr runs in owned-only mode, and the option begins with `~`, it will be expanded to the home directory of the current user.

When angrr does not run in owned-only mode, and the option begins with `~`, it will be expanded to the home of all users discovered respectively.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies`

Policies for temporary GC roots(e.g. result and direnv).

**Type:** `attribute set of (open submodule of (TOML value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.enable`

Whether to enable this angrr policy.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.filter`

External filter program to further filter GC roots matched by this policy.

**Type:** `null or (open submodule of (TOML value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.filter.arguments`

Extra command-line arguments pass to the external filter program.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.filter.program`

Path to the external filter program.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.ignore-prefixes`

List of path prefixes to ignore.

If null is specified, angrr builtin settings will be used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.ignore-prefixes-in-home`

Path prefixes to ignore under home directory.

If null is specified, angrr builtin settings will be used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.path-regex`

Regex pattern to match the GC root path.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.period`

Retention period for the GC roots matched by this policy.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.temporary-root-policies.<name>.priority`

Priority of this policy.

Lower number means higher priority, if multiple policies monitor the same path, the one with higher priority will be applied.

**Type:** `signed integer`

**Default:**

```nix
100
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.settings.touch.project-globs`

List of glob patterns to include or exclude files when touching GC roots.

Only applied when `angrr touch` is invoked with the `--project` flag. Patterns use an inverted gitignore-style semantics. See <https://docs.rs/ignore/latest/ignore/overrides/struct.OverrideBuilder.html#method.add>.

**Type:** `list of string`

**Default:**

```nix
[
  "!.git"
]
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.timer.enable`

Whether to enable angrr timer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `services.angrr.timer.dates`

How often or when the retention policy is performed.

**Type:** `string`

**Default:**

```nix
"03:00"
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)
