---
title: "services.prometheus.scrapeConfigs.*.basic_auth"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.scrapeConfigs.%2A.basic_auth"
license: "MIT"
options: 4
part_of: "services/prometheus/scrapeConfigs.md"
---

# services.prometheus.scrapeConfigs.\*.basic_auth

## `services.prometheus.scrapeConfigs.*.basic_auth`

Sets the `Authorization` header on every scrape request with the configured username and password. password and password_file are mutually exclusive.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.basic_auth.password`

HTTP password

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.basic_auth.password_file`

HTTP password file

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.basic_auth.username`

HTTP username

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)
