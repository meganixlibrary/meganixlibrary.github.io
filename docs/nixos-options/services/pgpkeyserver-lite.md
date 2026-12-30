---
title: "services.pgpkeyserver-lite"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pgpkeyserver-lite"
license: "MIT"
options: 5
---

# services.pgpkeyserver-lite

## `services.pgpkeyserver-lite.enable`

Whether to enable pgpkeyserver-lite on a nginx vHost proxying to a gpg keyserver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/pgpkeyserver-lite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pgpkeyserver-lite.nix)

## `services.pgpkeyserver-lite.package`

The pgpkeyserver-lite package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pgpkeyserver-lite
```

**Declared in:** [nixos/modules/services/web-apps/pgpkeyserver-lite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pgpkeyserver-lite.nix)

## `services.pgpkeyserver-lite.hkpAddress`

Which IP address the sks-keyserver is listening on.

**Type:** `string`

**Default:**

```nix
head config.services.sks.hkpAddress
```

**Declared in:** [nixos/modules/services/web-apps/pgpkeyserver-lite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pgpkeyserver-lite.nix)

## `services.pgpkeyserver-lite.hkpPort`

Which port the sks-keyserver is listening on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.sks.hkpPort
```

**Declared in:** [nixos/modules/services/web-apps/pgpkeyserver-lite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pgpkeyserver-lite.nix)

## `services.pgpkeyserver-lite.hostname`

Which hostname to set the vHost to that is proxying to sks.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/pgpkeyserver-lite.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pgpkeyserver-lite.nix)
