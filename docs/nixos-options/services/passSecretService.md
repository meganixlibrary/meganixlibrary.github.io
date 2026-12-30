---
title: "services.passSecretService"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.passSecretService"
license: "MIT"
options: 2
---

# services.passSecretService

## `services.passSecretService.enable`

Whether to enable pass secret service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/pass-secret-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pass-secret-service.nix)

## `services.passSecretService.package`

The pass-secret-service package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pass-secret-service
```

**Example:**

```nix
pass-secret-service.override { python3 = pkgs.python315 }
```

**Declared in:** [nixos/modules/services/security/pass-secret-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pass-secret-service.nix)
