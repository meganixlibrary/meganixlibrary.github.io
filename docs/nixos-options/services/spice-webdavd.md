---
title: "services.spice-webdavd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.spice-webdavd"
license: "MIT"
options: 2
---

# services.spice-webdavd

## `services.spice-webdavd.enable`

Whether to enable the spice guest webdav proxy daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/spice-webdavd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spice-webdavd.nix)

## `services.spice-webdavd.package`

The phodav package to use.

**Type:** `package`

**Default:**

```nix
pkgs.phodav
```

**Declared in:** [nixos/modules/services/misc/spice-webdavd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spice-webdavd.nix)
