---
title: "services.recyclarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.recyclarr"
license: "MIT"
options: 7
---

# services.recyclarr

## `services.recyclarr.enable`

Whether to enable recyclarr service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/recyclarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/recyclarr.nix)

## `services.recyclarr.package`

The recyclarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.recyclarr
```

**Declared in:** [nixos/modules/services/misc/recyclarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/recyclarr.nix)

## `services.recyclarr.command`

The recyclarr command to run (e.g., sync).

**Type:** `string`

**Default:**

```nix
"sync"
```

**Declared in:** [nixos/modules/services/misc/recyclarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/recyclarr.nix)

## `services.recyclarr.configuration`

Recyclarr YAML configuration as a Nix attribute set.

For detailed configuration options and examples, see the [official configuration reference](https://recyclarr.dev/wiki/yaml/config-reference/).

The configuration is processed using [utils.genJqSecretsReplacement](https://github.com/NixOS/nixpkgs/blob/master/nixos/lib/utils.nix#L232-L331) to handle secret substitution.

```

```

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  radarr = {
    radarr-main = {
      api_key = {
        _secret = "/run/credentials/recyclarr.service/radarr-api_key";
      };
      base_url = "http://localhost:7878";
      instance_name = "main";
    };
  };
  sonarr = {
    sonarr-main = {
      api_key = {
        _secret = "/run/credentials/recyclarr.service/sonarr-api_key";
      };
      base_url = "http://localhost:8989";
      instance_name = "main";
    };
  };
}
```

**Declared in:** [nixos/modules/services/misc/recyclarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/recyclarr.nix)

## `services.recyclarr.group`

Group under which recyclarr runs.

**Type:** `string`

**Default:**

```nix
"recyclarr"
```

**Declared in:** [nixos/modules/services/misc/recyclarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/recyclarr.nix)

## `services.recyclarr.schedule`

When to run recyclarr in systemd calendar format.

**Type:** `string`

**Default:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/misc/recyclarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/recyclarr.nix)

## `services.recyclarr.user`

User account under which recyclarr runs.

**Type:** `string`

**Default:**

```nix
"recyclarr"
```

**Declared in:** [nixos/modules/services/misc/recyclarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/recyclarr.nix)
