---
title: "services.unpackerr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.unpackerr"
license: "MIT"
options: 5
---

# services.unpackerr

## `services.unpackerr.enable`

Whether to enable Unpackerr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/unpackerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/unpackerr.nix)

## `services.unpackerr.package`

The unpackerr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.unpackerr
```

**Declared in:** [nixos/modules/services/misc/unpackerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/unpackerr.nix)

## `services.unpackerr.group`

Group under which Unpackerr runs.

**Type:** `string`

**Default:**

```nix
"unpackerr"
```

**Declared in:** [nixos/modules/services/misc/unpackerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/unpackerr.nix)

## `services.unpackerr.settings`

Unpackerr TOML configuration as a Nix attribute set. Refer to [Unpackerr docs](https://unpackerr.zip/docs/install/configuration) for details. For setting secrets refer to this [section](https://unpackerr.zip/docs/install/configuration/#secrets-and-passwords).

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  radarr = [
    {
      api_key = "0123456789abcdef0123456789abcdef";
      url = "http://127.0.0.1:8989";
    }
  ];
  sonarr = [
    {
      api_key = "0123456789abcdef0123456789abcdef";
      url = "http://127.0.0.1:7878";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/misc/unpackerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/unpackerr.nix)

## `services.unpackerr.user`

User account under which Unpackerr runs.

**Type:** `string`

**Default:**

```nix
"unpackerr"
```

**Declared in:** [nixos/modules/services/misc/unpackerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/unpackerr.nix)
