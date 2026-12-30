---
title: "virtualisation.rosetta"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.rosetta"
license: "MIT"
options: 2
---

# virtualisation.rosetta

## `virtualisation.rosetta.enable`

Whether to enable [Rosetta](https://developer.apple.com/documentation/apple-silicon/about-the-rosetta-translation-environment) support.

This feature requires the system to be a virtualised guest on an Apple silicon host.

The default settings are suitable for the [UTM](https://docs.getutm.app/) virtualisation [package](https://search.nixos.org/packages?channel=unstable&show=utm&from=0&size=1&sort=relevance&type=packages&query=utm). Make sure to select 'Apple Virtualization' as the virtualisation engine and then tick the 'Enable Rosetta' option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/rosetta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/rosetta.nix)

## `virtualisation.rosetta.mountTag`

The VirtioFS mount tag for the Rosetta runtime, exposed by the host's virtualisation software.

If supported, your virtualisation software should provide instructions on how register the Rosetta runtime inside Linux guests. These instructions should mention the name of the mount tag used for the VirtioFS directory share that contains the Rosetta runtime.

**Type:** `string`

**Default:**

```nix
"rosetta"
```

**Declared in:** [nixos/modules/virtualisation/rosetta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/rosetta.nix)
