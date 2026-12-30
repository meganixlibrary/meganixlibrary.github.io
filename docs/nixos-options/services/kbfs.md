---
title: "services.kbfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kbfs"
license: "MIT"
options: 4
---

# services.kbfs

## `services.kbfs.enable`

Whether to mount the Keybase filesystem.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/kbfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kbfs.nix)

## `services.kbfs.enableRedirector`

Whether to enable the Keybase root redirector service, allowing any user to access KBFS files via `/keybase`, which will show different contents depending on the requester.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/kbfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kbfs.nix)

## `services.kbfs.extraFlags`

Additional flags to pass to the Keybase filesystem on launch.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-label kbfs"
  "-mount-type normal"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/kbfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kbfs.nix)

## `services.kbfs.mountPoint`

Mountpoint for the Keybase filesystem.

**Type:** `string`

**Default:**

```nix
"%h/keybase"
```

**Example:**

```nix
"/keybase"
```

**Declared in:** [nixos/modules/services/network-filesystems/kbfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kbfs.nix)
