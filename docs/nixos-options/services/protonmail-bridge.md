---
title: "services.protonmail-bridge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.protonmail-bridge"
license: "MIT"
options: 4
---

# services.protonmail-bridge

## `services.protonmail-bridge.enable`

Whether to enable protonmail bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/protonmail-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/protonmail-bridge.nix)

## `services.protonmail-bridge.package`

The protonmail-bridge package to use.

**Type:** `package`

**Default:**

```nix
pkgs.protonmail-bridge
```

**Declared in:** [nixos/modules/services/mail/protonmail-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/protonmail-bridge.nix)

## `services.protonmail-bridge.logLevel`

Log level of the Proton Mail Bridge service. If set to null then the service uses it's default log level.

**Type:** `null or one of "panic", "fatal", "error", "warn", "info", "debug"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/protonmail-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/protonmail-bridge.nix)

## `services.protonmail-bridge.path`

List of derivations to put in protonmail-bridge's path.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ pass gnome-keyring ]
```

**Declared in:** [nixos/modules/services/mail/protonmail-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/protonmail-bridge.nix)
