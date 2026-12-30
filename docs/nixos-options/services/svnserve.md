---
title: "services.svnserve"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.svnserve"
license: "MIT"
options: 2
---

# services.svnserve

## `services.svnserve.enable`

Whether to enable svnserve to serve Subversion repositories through the SVN protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/svnserve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/svnserve.nix)

## `services.svnserve.svnBaseDir`

Base directory from which Subversion repositories are accessed.

**Type:** `string`

**Default:**

```nix
"/repos"
```

**Declared in:** [nixos/modules/services/misc/svnserve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/svnserve.nix)
