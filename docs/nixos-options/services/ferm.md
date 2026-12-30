---
title: "services.ferm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ferm"
license: "MIT"
options: 3
---

# services.ferm

## `services.ferm.enable`

Whether to enable Ferm Firewall. *Warning*: Enabling this service WILL disable the existing NixOS firewall! Default firewall rules provided by packages are not considered at the moment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ferm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ferm.nix)

## `services.ferm.package`

The ferm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ferm
```

**Declared in:** [nixos/modules/services/networking/ferm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ferm.nix)

## `services.ferm.config`

Verbatim ferm.conf configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

empty firewall, allows any traffic

**Declared in:** [nixos/modules/services/networking/ferm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ferm.nix)
