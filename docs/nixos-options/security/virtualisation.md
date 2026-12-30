---
title: "security.virtualisation"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.virtualisation"
license: "MIT"
options: 1
---

# security.virtualisation

## `security.virtualisation.flushL1DataCache`

Whether the hypervisor should flush the L1 data cache before entering guests. See also [`security.allowSimultaneousMultithreading`](../security.md#securityallowsimultaneousmultithreading).

- `null`: uses the kernel default
- `"never"`: disables L1 data cache flushing entirely. May be appropriate if all guests are trusted.
- `"cond"`: flushes L1 data cache only for pre-determined code paths. May leak information about the host address space layout.
- `"always"`: flushes L1 data cache every time the hypervisor enters the guest. May incur significant performance cost.

**Type:** `null or one of "never", "cond", "always"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/misc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/misc.nix)
