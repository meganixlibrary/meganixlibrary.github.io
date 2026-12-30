---
title: "services.autotierfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.autotierfs"
license: "MIT"
options: 3
---

# services.autotierfs

## `services.autotierfs.enable`

Whether to enable the autotier passthrough tiering filesystem.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/autotierfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/autotierfs.nix)

## `services.autotierfs.package`

The autotier package to use.

**Type:** `package`

**Default:**

```nix
pkgs.autotier
```

**Declared in:** [nixos/modules/services/autotierfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/autotierfs.nix)

## `services.autotierfs.settings`

The contents of the configuration file for autotier. See the [autotier repo](https://github.com/45Drives/autotier#configuration) for supported values.

**Type:** `open submodule of attribute set of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/mnt/autotier" = {
    Global = {
      "Log Level" = 1;
      "Tier Period" = 1000;
      "Copy Buffer Size" = "1 MiB";
    };
    "Tier 1" = {
      Path = "/mnt/tier1";
      Quota = "30GiB";
    };
    "Tier 2" = {
      Path = "/mnt/tier2";
      Quota = "200GiB";
    };
  };
}
```

**Declared in:** [nixos/modules/services/autotierfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/autotierfs.nix)
