---
title: "services.fprintd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fprintd"
license: "MIT"
options: 5
---

# services.fprintd

## `services.fprintd.enable`

Whether to enable fprintd daemon and PAM module for fingerprint readers handling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/fprintd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/fprintd.nix)

## `services.fprintd.enablePam`

When enabled, PAM services will be configured to use fprintd for authorization.

> **Note:** Enabling this option will add fingerprint-based authorization to all PAM services, including those which can authorize users in the background. If this is undesired, you can override this setting on a per-service basis through `config.security.pam.services.<name>.fprintAuth`. See https://github.com/NixOS/nixpkgs/issues/442117

**Type:** `boolean`

**Default:**

```nix
config.services.fprintd.enable
```

**Declared in:** [nixos/modules/services/security/fprintd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/fprintd.nix)

## `services.fprintd.package`

fprintd package to use.

**Type:** `package`

**Default:**

```nix
if config.services.fprintd.tod.enable then pkgs.fprintd-tod else pkgs.fprintd
```

**Declared in:** [nixos/modules/services/security/fprintd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/fprintd.nix)

## `services.fprintd.tod.enable`

Whether to enable Touch OEM Drivers library support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/fprintd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/fprintd.nix)

## `services.fprintd.tod.driver`

Touch OEM Drivers (TOD) package to use.

**Type:** `package`

**Example:**

```nix
pkgs.libfprint-2-tod1-goodix
```

**Declared in:** [nixos/modules/services/security/fprintd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/fprintd.nix)
