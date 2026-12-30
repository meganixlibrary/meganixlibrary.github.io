---
title: "services.castsponsorskip"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.castsponsorskip"
license: "MIT"
options: 3
---

# services.castsponsorskip

## `services.castsponsorskip.enable`

Whether to enable castsponsorskip.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/castsponsorskip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/castsponsorskip.nix)

## `services.castsponsorskip.package`

The castsponsorskip package to use.

**Type:** `package`

**Default:**

```nix
pkgs.castsponsorskip
```

**Declared in:** [nixos/modules/services/misc/castsponsorskip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/castsponsorskip.nix)

## `services.castsponsorskip.config`

Configuration for the service. List of options all options <https://github.com/gabe565/CastSponsorSkip/blob/main/docs/envs.md>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CSS_SKIP_SPONSORS = false;
}
```

**Declared in:** [nixos/modules/services/misc/castsponsorskip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/castsponsorskip.nix)
