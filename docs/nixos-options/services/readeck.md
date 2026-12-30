---
title: "services.readeck"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.readeck"
license: "MIT"
options: 4
---

# services.readeck

## `services.readeck.enable`

Whether to enable Readeck.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/readeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/readeck.nix)

## `services.readeck.package`

The readeck package to use.

**Type:** `package`

**Default:**

```nix
pkgs.readeck
```

**Declared in:** [nixos/modules/services/web-apps/readeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/readeck.nix)

## `services.readeck.environmentFile`

File containing environment variables to be passed to Readeck. May be used to provide the Readeck secret key by setting the READECK_SECRET_KEY variable.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/readeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/readeck.nix)

## `services.readeck.settings`

Additional configuration for Readeck, see <https://readeck.org/en/docs/configuration> for supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  main = {
    log_level = "debug";
  };
  server = {
    port = 9000;
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/readeck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/readeck.nix)
