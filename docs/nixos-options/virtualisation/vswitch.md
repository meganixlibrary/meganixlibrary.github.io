---
title: "virtualisation.vswitch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.vswitch"
license: "MIT"
options: 3
---

# virtualisation.vswitch

## `virtualisation.vswitch.enable`

Whether to enable Open vSwitch. A configuration daemon (ovs-server) will be started.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/openvswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/openvswitch.nix)

## `virtualisation.vswitch.package`

The openvswitch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openvswitch
```

**Declared in:** [nixos/modules/virtualisation/openvswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/openvswitch.nix)

## `virtualisation.vswitch.resetOnStart`

Whether to reset the Open vSwitch configuration database to a default configuration on every start of the systemd `ovsdb.service`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/openvswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/openvswitch.nix)
