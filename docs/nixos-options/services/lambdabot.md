---
title: "services.lambdabot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lambdabot"
license: "MIT"
options: 3
---

# services.lambdabot

## `services.lambdabot.enable`

Enable the Lambdabot IRC bot

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/lambdabot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lambdabot.nix)

## `services.lambdabot.package`

The lambdabot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lambdabot
```

**Declared in:** [nixos/modules/services/networking/lambdabot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lambdabot.nix)

## `services.lambdabot.script`

Lambdabot script

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/lambdabot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lambdabot.nix)
