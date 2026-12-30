---
title: "services.prometheus.scrapeConfigs.*.file_sd_configs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.scrapeConfigs.%2A.file_sd_configs"
license: "MIT"
options: 3
part_of: "services/prometheus/scrapeConfigs.md"
---

# services.prometheus.scrapeConfigs.\*.file_sd_configs

## `services.prometheus.scrapeConfigs.*.file_sd_configs`

List of file service discovery configurations.

**Type:** `null or (list of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.file_sd_configs.*.files`

Patterns for files from which target groups are extracted. Refer to the Prometheus documentation for permitted filename patterns and formats.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.file_sd_configs.*.refresh_interval`

Refresh interval to re-read the files.

Defaults to `5m` in prometheus when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)
