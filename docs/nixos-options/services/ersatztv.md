---
title: "services.ersatztv"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ersatztv"
license: "MIT"
options: 7
---

# services.ersatztv

## `services.ersatztv.enable`

Whether to enable ErsatzTV.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/ersatztv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ersatztv.nix)

## `services.ersatztv.package`

The ersatztv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ersatztv
```

**Declared in:** [nixos/modules/services/misc/ersatztv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ersatztv.nix)

## `services.ersatztv.baseUrl`

Base URL to support reverse proxies that use paths (e.g. `/ersatztv`)

**Type:** `string`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/services/misc/ersatztv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ersatztv.nix)

## `services.ersatztv.environment`

Environment variables to set for the ErsatzTV service.

**Type:** `attribute set of (string or signed integer or floating point number or boolean or absolute path or package)`

**Default:**

```nix
{
  ETV_BASE_URL = "/";
  ETV_UI_PORT = 8409;
}
```

**Example:**

```nix
{
  ETV_STREAMING_PORT = 8001;
  ETV_UI_PORT = 8000;
}
```

**Declared in:** [nixos/modules/services/misc/ersatztv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ersatztv.nix)

## `services.ersatztv.group`

Group under which ErsatzTV runs.

**Type:** `string`

**Default:**

```nix
"ersatztv"
```

**Declared in:** [nixos/modules/services/misc/ersatztv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ersatztv.nix)

## `services.ersatztv.openFirewall`

Open the default ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/ersatztv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ersatztv.nix)

## `services.ersatztv.user`

User account under which ErsatzTV runs.

**Type:** `string`

**Default:**

```nix
"ersatztv"
```

**Declared in:** [nixos/modules/services/misc/ersatztv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ersatztv.nix)
