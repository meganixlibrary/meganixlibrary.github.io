---
title: "services.sysstat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sysstat"
license: "MIT"
options: 3
---

# services.sysstat

## `services.sysstat.enable`

Whether to enable sar system activity collection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/sysstat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/sysstat.nix)

## `services.sysstat.collect-args`

Arguments to pass sa1 when collecting statistics

**Type:** `string`

**Default:**

```nix
"1 1"
```

**Declared in:** [nixos/modules/services/monitoring/sysstat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/sysstat.nix)

## `services.sysstat.collect-frequency`

OnCalendar specification for sysstat-collect

**Type:** `string`

**Default:**

```nix
"*:00/10"
```

**Declared in:** [nixos/modules/services/monitoring/sysstat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/sysstat.nix)
