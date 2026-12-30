---
title: "services.whoami"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.whoami"
license: "MIT"
options: 4
---

# services.whoami

## `services.whoami.enable`

Whether to enable whoami.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/whoami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/whoami.nix)

## `services.whoami.package`

The whoami package to use.

**Type:** `package`

**Default:**

```nix
pkgs.whoami
```

**Declared in:** [nixos/modules/services/web-apps/whoami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/whoami.nix)

## `services.whoami.extraArgs`

Extra command line arguments to pass to whoami. See <https://github.com/traefik/whoami#flags> for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/whoami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/whoami.nix)

## `services.whoami.port`

The port whoami should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/web-apps/whoami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/whoami.nix)
