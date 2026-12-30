---
title: "services.connman"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.connman"
license: "MIT"
options: 7
---

# services.connman

## `services.connman.enable`

Whether to use ConnMan for managing your network connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/connman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/connman.nix)

## `services.connman.enableVPN`

Whether to enable ConnMan VPN service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/connman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/connman.nix)

## `services.connman.package`

The connman package / build flavor

**Type:** `package`

**Default:**

```nix
pkgs.connman
```

**Example:**

```nix
pkgs.connmanFull
```

**Declared in:** [nixos/modules/services/networking/connman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/connman.nix)

## `services.connman.extraConfig`

Configuration lines appended to the generated connman configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/connman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/connman.nix)

## `services.connman.extraFlags`

Extra flags to pass to connmand

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--nodnsproxy"
]
```

**Declared in:** [nixos/modules/services/networking/connman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/connman.nix)

## `services.connman.networkInterfaceBlacklist`

Default blacklisted interfaces, this includes NixOS containers interfaces (ve).

**Type:** `list of string`

**Default:**

```nix
[
  "vmnet"
  "vboxnet"
  "virbr"
  "ifb"
  "ve"
]
```

**Declared in:** [nixos/modules/services/networking/connman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/connman.nix)

## `services.connman.wifi.backend`

Specify the Wi-Fi backend used. Currently supported are `wpa_supplicant` or `iwd`.

**Type:** `one of "wpa_supplicant", "iwd"`

**Default:**

```nix
"wpa_supplicant"
```

**Declared in:** [nixos/modules/services/networking/connman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/connman.nix)
