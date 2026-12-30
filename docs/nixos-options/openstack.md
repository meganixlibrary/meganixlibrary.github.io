---
title: "openstack"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=openstack"
license: "MIT"
options: 3
---

# openstack

## `openstack.zfs.datasets`

Datasets to create under the `tank` and `boot` zpools.

**NOTE:** This option is used only at image creation time, and does not attempt to declaratively create or manage datasets on an existing system.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/openstack-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/openstack-options.nix)

## `openstack.zfs.datasets.<name>.mount`

Where to mount this dataset.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/openstack-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/openstack-options.nix)

## `openstack.zfs.datasets.<name>.properties`

Properties to set on this dataset.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/openstack-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/openstack-options.nix)
