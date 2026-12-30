---
title: "services.prometheus.scrapeConfigs.*.static_configs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.scrapeConfigs.%2A.static_configs"
license: "MIT"
options: 3
part_of: "services/prometheus/scrapeConfigs.md"
---

# services.prometheus.scrapeConfigs.\*.static_configs

## `services.prometheus.scrapeConfigs.*.static_configs`

List of labeled target groups for this job.

**Type:** `null or (list of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.static_configs.*.labels`

Labels assigned to all metrics scraped from the targets.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.static_configs.*.targets`

The targets specified by the target group.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)
