---
title: "services.swapspace"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.swapspace"
license: "MIT"
options: 14
---

# services.swapspace

## `services.swapspace.enable`

Whether to enable Swapspace, a dynamic swap space manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.package`

The swapspace package to use.

**Type:** `package`

**Default:**

```nix
pkgs.swapspace
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.extraArgs`

Any extra arguments to pass to swapspace

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-P"
  "-v"
]
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.installWrapper`

This will add swapspace wrapped with the generated config, to environment.systemPackages

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings`

Config file for swapspace. See the options here: <https://github.com/Tookmund/Swapspace/blob/master/swapspace.conf>

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.buffer_elasticity`

Percentage of buffer space considered to be "free"

**Type:** `integer between 0 and 100 (both inclusive)`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.cache_elasticity`

Percentage of cache space considered to be "free"

**Type:** `integer between 0 and 100 (both inclusive)`

**Default:**

```nix
80
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.cooldown`

Duration (roughly in seconds) of the moratorium on swap allocation that is instated if disk space runs out, or the cooldown time after a new swapfile is successfully allocated before swapspace will consider deallocating swap space again. The default cooldown period is about 10 minutes.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
600
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.freetarget`

Percentage of free space swapspace should aim for when adding swapspace. This should fall somewhere between lower_freelimit and upper_freelimit.

**Type:** `integer between 2 and 99 (both inclusive)`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.lower_freelimit`

Lower free-space threshold: if the percentage of free space drops below this number, additional swapspace is allocated

**Type:** `integer between 0 and 99 (both inclusive)`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.max_swapsize`

Greatest allowed size for individual swapfiles

**Type:** `string`

**Default:**

```nix
"2t"
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.min_swapsize`

Smallest allowed size for individual swapfiles

**Type:** `string`

**Default:**

```nix
"4m"
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.swappath`

Location where swapspace may create and delete swapfiles

**Type:** `string`

**Default:**

```nix
"/var/lib/swapspace"
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)

## `services.swapspace.settings.upper_freelimit`

Upper free-space threshold: if the percentage of free space exceeds this number, swapspace will attempt to free up swapspace

**Type:** `integer between 0 and 100 (both inclusive)`

**Default:**

```nix
60
```

**Declared in:** [nixos/modules/services/system/swapspace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/swapspace.nix)
