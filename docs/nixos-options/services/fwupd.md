---
title: "services.fwupd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fwupd"
license: "MIT"
options: 9
---

# services.fwupd

## `services.fwupd.enable`

Whether to enable fwupd, a DBus service that allows applications to update firmware.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)

## `services.fwupd.package`

The fwupd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fwupd
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)

## `services.fwupd.daemonSettings`

Configurations for the fwupd daemon.

**Type:** `open submodule of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)

## `services.fwupd.daemonSettings.DisabledDevices`

List of device GUIDs to be disabled.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "2082b5e0-7a64-478a-b1b2-e3404fab6dad"
]
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)

## `services.fwupd.daemonSettings.DisabledPlugins`

List of plugins to be disabled.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "udev"
]
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)

## `services.fwupd.daemonSettings.EspLocation`

The EFI system partition (ESP) path used if UDisks is not available or if this partition is not mounted at /boot/efi, /boot, or /efi

**Type:** `absolute path`

**Default:**

```nix
config.boot.loader.efi.efiSysMountPoint
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)

## `services.fwupd.extraRemotes`

Enables extra remotes in fwupd. See `/etc/fwupd/remotes.d`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "lvfs-testing"
]
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)

## `services.fwupd.extraTrustedKeys`

Installing a public key allows firmware signed with a matching private key to be recognized as trusted, which may require less authentication to install than for untrusted files. By default trusted firmware can be upgraded (but not downgraded) without the user or administrator password. Only very few keys are installed by default.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ /etc/nixos/fwupd/myfirmware.pem ]
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)

## `services.fwupd.uefiCapsuleSettings`

UEFI capsule configurations for the fwupd daemon.

**Type:** `open submodule of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/fwupd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/fwupd.nix)
