---
title: "services.prometheus.scrapeConfigs.*.azure_sd_configs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.scrapeConfigs.%2A.azure_sd_configs"
license: "MIT"
options: 17
part_of: "services/prometheus/scrapeConfigs.md"
---

# services.prometheus.scrapeConfigs.\*.azure_sd_configs

## `services.prometheus.scrapeConfigs.*.azure_sd_configs`

List of Azure service discovery configurations.

**Type:** `null or (list of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.authentication_method`

The authentication method, either OAuth or ManagedIdentity. See <https://docs.microsoft.com/en-us/azure/active-directory/managed-identities-azure-resources/overview>

Defaults to `OAuth` in prometheus when set to `null`.

**Type:** `null or one of "OAuth", "ManagedIdentity"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.client_id`

Optional client ID. Only required with authentication_method OAuth.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.client_secret`

Optional client secret. Only required with authentication_method OAuth.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.environment`

The Azure environment.

Defaults to `AzurePublicCloud` in prometheus when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.follow_redirects`

Configure whether HTTP requests follow HTTP 3xx redirects.

Defaults to `true` in prometheus when set to `null`.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.port`

The port to scrape metrics from. If using the public IP address, this must instead be specified in the relabeling rule.

Defaults to `80` in prometheus when set to `null`.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.proxy_url`

Optional proxy URL.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.refresh_interval`

Refresh interval to re-read the instance list.

Defaults to `300s` in prometheus when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.subscription_id`

The subscription ID.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.tenant_id`

Optional tenant ID. Only required with authentication_method OAuth.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.tls_config`

TLS configuration.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.tls_config.ca_file`

CA certificate to validate API server certificate with.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.tls_config.cert_file`

Certificate file for client cert authentication to the server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.tls_config.insecure_skip_verify`

Disable validation of the server certificate.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.tls_config.key_file`

Key file for client cert authentication to the server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.azure_sd_configs.*.tls_config.server_name`

ServerName extension to indicate the name of the server. http://tools.ietf.org/html/rfc4366#section-3.1

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)
