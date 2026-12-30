---
title: "services.inspircd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.inspircd"
license: "MIT"
options: 3
---

# services.inspircd

## `services.inspircd.enable`

Whether to enable InspIRCd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/inspircd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/inspircd.nix)

## `services.inspircd.package`

The InspIRCd package to use. This is mainly useful to specify an overridden version of the `pkgs.inspircd` dervivation, for example if you want to use a more minimal InspIRCd distribution with less modules enabled or with modules enabled which can't be distributed in binary form due to licensing issues.

**Type:** `package`

**Default:**

```nix
pkgs.inspircd
```

**Example:**

```nix
pkgs.inspircdMinimal
```

**Declared in:** [nixos/modules/services/networking/inspircd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/inspircd.nix)

## `services.inspircd.config`

Verbatim `inspircd.conf` file. For a list of options, consult the [InspIRCd documentation](https://docs.inspircd.org/3/configuration/), the [Module documentation](https://docs.inspircd.org/3/modules/) and the example configuration files distributed with `pkgs.inspircd.doc`

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/networking/inspircd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/inspircd.nix)
