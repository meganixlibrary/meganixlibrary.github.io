---
title: "services.prometheus.scrapeConfigs.*.puppetdb_sd_configs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.scrapeConfigs.%2A.puppetdb_sd_configs"
license: "MIT"
options: 29
part_of: "services/prometheus/scrapeConfigs.md"
---

# services.prometheus.scrapeConfigs.\*.puppetdb_sd_configs

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs`

List of PuppetDB service discovery configurations.

**Type:** `null or (list of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.authorization`

Optional `Authorization` header configuration.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.authorization.credentials`

Sets the credentials. It is mutually exclusive with `credentials_file`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.authorization.credentials_file`

Sets the credentials to the credentials read from the configured file. It is mutually exclusive with `credentials`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.authorization.type`

Sets the authentication type.

Defaults to `Bearer` in prometheus when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.basic_auth`

Optional HTTP basic authentication information.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.basic_auth.password`

HTTP password

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.basic_auth.password_file`

HTTP password file

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.basic_auth.username`

HTTP username

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.follow_redirects`

Configure whether HTTP requests follow HTTP 3xx redirects.

Defaults to `true` in prometheus when set to `null`.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.include_parameters`

Whether to include the parameters as meta labels. Due to the differences between parameter types and Prometheus labels, some parameters might not be rendered. The format of the parameters might also change in future releases.

Note: Enabling this exposes parameters in the Prometheus UI and API. Make sure that you don't have secrets exposed as parameters if you enable this.

Defaults to `false` in prometheus when set to `null`.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.oauth2`

Optional OAuth 2.0 configuration. Cannot be used at the same time as basic_auth or authorization.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.oauth2.client_id`

OAuth client ID.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.oauth2.client_secret`

OAuth client secret.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.oauth2.client_secret_file`

Read the client secret from a file. It is mutually exclusive with `client_secret`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.oauth2.endpoint_params`

Optional parameters to append to the token URL.

**Type:** `null or (attribute set of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.oauth2.scopes`

Scopes for the token request.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.oauth2.token_url`

The URL to fetch the token from.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.port`

The port to scrape metrics from.

Defaults to `80` in prometheus when set to `null`.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.proxy_url`

Optional proxy URL.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.query`

Puppet Query Language (PQL) query. Only resources are supported. <https://puppet.com/docs/puppetdb/latest/api/query/v4/pql.html>

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.refresh_interval`

Refresh interval to re-read the resources list.

Defaults to `60s` in prometheus when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.tls_config`

TLS configuration.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.tls_config.ca_file`

CA certificate to validate API server certificate with.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.tls_config.cert_file`

Certificate file for client cert authentication to the server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.tls_config.insecure_skip_verify`

Disable validation of the server certificate.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.tls_config.key_file`

Key file for client cert authentication to the server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.tls_config.server_name`

ServerName extension to indicate the name of the server. http://tools.ietf.org/html/rfc4366#section-3.1

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.scrapeConfigs.*.puppetdb_sd_configs.*.url`

The URL of the PuppetDB root query endpoint.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)
