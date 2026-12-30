---
title: "services.infnoise"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.infnoise"
license: "MIT"
options: 2
---

# services.infnoise

## `services.infnoise.enable`

Whether to enable the Infinite Noise TRNG driver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/infnoise.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/infnoise.nix)

## `services.infnoise.fillDevRandom`

Whether to run the infnoise driver as a daemon to refill /dev/random.

If disabled, you can use the `infnoise` command-line tool to manually obtain randomness.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/infnoise.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/infnoise.nix)
