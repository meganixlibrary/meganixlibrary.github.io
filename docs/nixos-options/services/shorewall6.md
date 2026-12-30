---
title: "services.shorewall6"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.shorewall6"
license: "MIT"
options: 3
---

# services.shorewall6

## `services.shorewall6.enable`

Whether to enable Shorewall IPv6 Firewall.

> **Warning:** Enabling this service WILL disable the existing NixOS firewall! Default firewall rules provided by packages are not considered at the moment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/shorewall6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shorewall6.nix)

## `services.shorewall6.package`

The shorewall package to use.

**Type:** `package`

**Default:**

```nix
pkgs.shorewall
```

**Declared in:** [nixos/modules/services/networking/shorewall6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shorewall6.nix)

## `services.shorewall6.configs`

This option defines the Shorewall configs. The attribute name defines the name of the config, and the attribute value defines the content of the config.

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/shorewall6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shorewall6.nix)
