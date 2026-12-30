---
title: "services.tlp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tlp"
license: "MIT"
options: 6
---

# services.tlp

## `services.tlp.enable`

Whether to enable the TLP power management daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/tlp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tlp.nix)

## `services.tlp.package`

The tlp package to use.

**Type:** `package`

**Default:**

```nix
"pkgs.tlp.override { enableRDW = config.networking.networkmanager.enable; }"
```

**Declared in:** [nixos/modules/services/hardware/tlp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tlp.nix)

## `services.tlp.extraConfig`

Verbatim additional configuration variables for TLP. DEPRECATED: use services.tlp.settings instead.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/tlp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tlp.nix)

## `services.tlp.pd.enable`

Whether to enable the power-profiles-daemon like DBus interface for TLP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/tlp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tlp.nix)

## `services.tlp.pd.package`

The tlp-pd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tlp-pd
```

**Declared in:** [nixos/modules/services/hardware/tlp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tlp.nix)

## `services.tlp.settings`

Options passed to TLP. See <https://linrunner.de/tlp> for all supported options..

**Type:** `attribute set of (boolean or signed integer or floating point number or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SATA_LINKPWR_ON_BAT = "med_power_with_dipm";
  USB_BLACKLIST_PHONE = 1;
}
```

**Declared in:** [nixos/modules/services/hardware/tlp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tlp.nix)
