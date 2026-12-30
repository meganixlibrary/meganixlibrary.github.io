---
title: "services.ananicy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ananicy"
license: "MIT"
options: 7
---

# services.ananicy

## `services.ananicy.enable`

Whether to enable Ananicy, an auto nice daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/ananicy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ananicy.nix)

## `services.ananicy.package`

The ananicy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ananicy
```

**Example:**

```nix
ananicy-cpp
```

**Declared in:** [nixos/modules/services/misc/ananicy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ananicy.nix)

## `services.ananicy.extraCgroups`

Cgroups to write in 'nixCgroups.cgroups'. See: <https://gitlab.com/ananicy-cpp/ananicy-cpp/#cgroups>

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    CPUQuota = 80;
    cgroup = "cpu80";
  }
]
```

**Declared in:** [nixos/modules/services/misc/ananicy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ananicy.nix)

## `services.ananicy.extraRules`

Rules to write in 'nixRules.rules'. See: <https://github.com/Nefelim4ag/Ananicy#configuration> <https://gitlab.com/ananicy-cpp/ananicy-cpp/#global-configuration>

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "eog";
    type = "Image-Viewer";
  }
  {
    name = "fdupes";
    type = "BG_CPUIO";
  }
]
```

**Declared in:** [nixos/modules/services/misc/ananicy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ananicy.nix)

## `services.ananicy.extraTypes`

Types to write in 'nixTypes.types'. See: <https://gitlab.com/ananicy-cpp/ananicy-cpp/#types>

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    nice = 19;
    other_parameter = "value";
    type = "my_type";
  }
  {
    ioclass = "idle";
    nice = 19;
    sched = "batch";
    type = "compiler";
  }
]
```

**Declared in:** [nixos/modules/services/misc/ananicy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ananicy.nix)

## `services.ananicy.rulesProvider`

Which package to copy default rules,types,cgroups from.

**Type:** `package`

**Default:**

```nix
pkgs.ananicy
```

**Example:**

```nix
ananicy-cpp
```

**Declared in:** [nixos/modules/services/misc/ananicy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ananicy.nix)

## `services.ananicy.settings`

See <https://github.com/Nefelim4ag/Ananicy/blob/master/ananicy.d/ananicy.conf>

**Type:** `attribute set of (signed integer or boolean or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  apply_nice = false;
}
```

**Declared in:** [nixos/modules/services/misc/ananicy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ananicy.nix)
