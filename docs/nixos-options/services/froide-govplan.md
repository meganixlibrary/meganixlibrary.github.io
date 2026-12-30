---
title: "services.froide-govplan"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.froide-govplan"
license: "MIT"
options: 7
---

# services.froide-govplan

## `services.froide-govplan.enable`

Whether to enable Gouvernment planer web app Govplan.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/froide-govplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/froide-govplan.nix)

## `services.froide-govplan.package`

The froide-govplan package to use.

**Type:** `package`

**Default:**

```nix
pkgs.froide-govplan
```

**Declared in:** [nixos/modules/services/web-apps/froide-govplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/froide-govplan.nix)

## `services.froide-govplan.dataDir`

Directory to store the Froide-Govplan server data.

**Type:** `string`

**Default:**

```nix
"/var/lib/froide-govplan"
```

**Declared in:** [nixos/modules/services/web-apps/froide-govplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/froide-govplan.nix)

## `services.froide-govplan.hostName`

FQDN for the froide-govplan instance.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/froide-govplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/froide-govplan.nix)

## `services.froide-govplan.secretKeyFile`

Path to a file containing the secret key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/froide-govplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/froide-govplan.nix)

## `services.froide-govplan.settings`

Configuration options to set in `extra_settings.py`.

**Type:** `open submodule of attribute set of (Python value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/froide-govplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/froide-govplan.nix)

## `services.froide-govplan.settings.ALLOWED_HOSTS`

A list of valid fully-qualified domain names (FQDNs) and/or IP addresses that can be used to reach the Froide-Govplan service.

**Type:** `list of string`

**Default:**

```nix
[
  "*"
]
```

**Declared in:** [nixos/modules/services/web-apps/froide-govplan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/froide-govplan.nix)
