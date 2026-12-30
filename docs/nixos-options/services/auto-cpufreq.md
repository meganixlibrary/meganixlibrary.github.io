---
title: "services.auto-cpufreq"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.auto-cpufreq"
license: "MIT"
options: 2
---

# services.auto-cpufreq

## `services.auto-cpufreq.enable`

Whether to enable auto-cpufreq daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/auto-cpufreq.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/auto-cpufreq.nix)

## `services.auto-cpufreq.settings`

Configuration for `auto-cpufreq`.

The available options can be found in [the example configuration file](https://github.com/AdnanHodzic/auto-cpufreq/blob/v3.1.0/auto-cpufreq.conf-example).

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  battery = {
    governor = "powersave";
    turbo = "never";
  };
  charger = {
    governor = "performance";
    turbo = "auto";
  };
}
```

**Declared in:** [nixos/modules/services/hardware/auto-cpufreq.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/auto-cpufreq.nix)
