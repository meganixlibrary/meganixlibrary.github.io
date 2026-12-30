---
title: "systemd.tpm2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.tpm2"
license: "MIT"
options: 2
---

# systemd.tpm2

## `systemd.tpm2.enable`

Whether to enable systemd TPM2 support.

**Type:** `boolean`

**Default:**

```nix
"systemd.package.withTpm2Units"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tpm2.nix)

## `systemd.tpm2.pcrphases.enable`

Whether to enable systemd boot phase measurements.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tpm2.nix)
