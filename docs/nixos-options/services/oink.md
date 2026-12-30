---
title: "services.oink"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.oink"
license: "MIT"
options: 7
---

# services.oink

## `services.oink.enable`

Whether to enable Oink, a dynamic DNS client for Porkbun.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/oink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/oink.nix)

## `services.oink.package`

The oink package to use.

**Type:** `package`

**Default:**

```nix
pkgs.oink
```

**Declared in:** [nixos/modules/services/networking/oink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/oink.nix)

## `services.oink.apiKeyFile`

Path to a file containing the API key to use when modifying DNS records.

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/oink-api-key"
```

**Declared in:** [nixos/modules/services/networking/oink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/oink.nix)

## `services.oink.domains`

List of attribute sets containing configuration for each domain.

Each attribute set must have two attributes, one named *domain* and another named *subdomain*. The domain attribute must specify the root domain that you want to configure, and the subdomain attribute must specify its subdomain if any. If you want to configure the root domain rather than a subdomain, leave the subdomain attribute as an empty string.

Additionally, you can use attributes from *services.oink.settings* to override settings per-domain.

Every domain listed here *must* have API access enabled in Porkbun's control panel.

**Type:** `list of attribute set of anything`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    domain = "nixos.org";
    subdomain = "";
    ttl = 1200;
  }
  {
    domain = "nixos.org";
    subdomain = "hydra";
  }
]
```

**Declared in:** [nixos/modules/services/networking/oink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/oink.nix)

## `services.oink.secretApiKeyFile`

Path to a file containing the secret API key to use when modifying DNS records.

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/oink-secret-api-key"
```

**Declared in:** [nixos/modules/services/networking/oink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/oink.nix)

## `services.oink.settings.interval`

Seconds to wait before sending another request.

**Type:** `integer between 60 and 172800 (both inclusive)`

**Default:**

```nix
900
```

**Declared in:** [nixos/modules/services/networking/oink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/oink.nix)

## `services.oink.settings.ttl`

The TTL ("Time to Live") value to set for your DNS records.

The TTL controls how long in seconds your records will be cached for. A smaller value will allow the record to update quicker.

**Type:** `integer between 600 and 172800 (both inclusive)`

**Default:**

```nix
600
```

**Declared in:** [nixos/modules/services/networking/oink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/oink.nix)
