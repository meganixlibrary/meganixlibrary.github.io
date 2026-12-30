---
title: "services.opensearch-dashboards"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opensearch-dashboards"
license: "MIT"
options: 4
---

# services.opensearch-dashboards

## `services.opensearch-dashboards.enable`

Whether to enable OpenSearch Dashboards.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/opensearch-dashboards.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch-dashboards.nix)

## `services.opensearch-dashboards.package`

The OpenSearch Dashboards package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opensearch-dashboards
```

**Declared in:** [nixos/modules/services/search/opensearch-dashboards.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch-dashboards.nix)

## `services.opensearch-dashboards.settings`

OpenSearch Dashboards settings.

Available settings can be found by looking at the [opensearch_dashboards.yml](https://github.com/opensearch-project/OpenSearch-Dashboards/blob/main/config/opensearch_dashboards.yml) from the Opensearch Dashboards repo.

`config/nixos_site_settings.json` file, attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting `opensearch_dashboards.yml` file, the `opensearch.password` key will be set to the contents of the `/run/keys/opensearch_password` file.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  opensearch = {
    username = "foo";
    password._secret = "/run/keys/opensearch_password";
  };

  server = {
    name = "your-hostname";
    port = 5601;
    maxPayloadbytes = 104857;
  };
};
```

**Declared in:** [nixos/modules/services/search/opensearch-dashboards.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch-dashboards.nix)

## `services.opensearch-dashboards.user`

The user to run OpenSearch Dashboards under.

**Type:** `string`

**Default:**

```nix
"opensearch-dashboards"
```

**Declared in:** [nixos/modules/services/search/opensearch-dashboards.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/opensearch-dashboards.nix)
