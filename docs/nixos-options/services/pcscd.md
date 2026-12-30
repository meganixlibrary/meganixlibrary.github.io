---
title: "services.pcscd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pcscd"
license: "MIT"
options: 7
---

# services.pcscd

## `services.pcscd.enable`

Whether to enable PCSC-Lite daemon, to access smart cards using SCard API (PC/SC).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/pcscd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pcscd.nix)

## `services.pcscd.package`

The pcsclite package to use.

**Type:** `package`

**Default:**

```nix
if config.security.polkit.enable then pkgs.pcscliteWithPolkit else pkgs.pcsclite
```

**Declared in:** [nixos/modules/services/hardware/pcscd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pcscd.nix)

## `services.pcscd.extendReaderNames`

String to append to every reader name. The special variable `$HOSTNAME` will be expanded to the current host name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
" $HOSTNAME"
```

**Declared in:** [nixos/modules/services/hardware/pcscd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pcscd.nix)

## `services.pcscd.extraArgs`

Extra command line arguments to be passed to the PCSC daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/pcscd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pcscd.nix)

## `services.pcscd.ignoreReaderNames`

List of reader name patterns for the PCSC daemon to ignore.

For more precise control, readers can be ignored through udev rules (cf. [`services.udev.extraRules`](udev.md#servicesudevextrarules)) by setting the `PCSCLITE_IGNORE` property, for example:

```
ACTION!="remove|unbind", SUBSYSTEM=="usb", ATTR{idVendor}=="20a0", ENV{PCSCLITE_IGNORE}="1"
```

**Type:** `list of string matching the pattern [^:]+`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "Nitrokey"
  "YubiKey"
]
```

**Declared in:** [nixos/modules/services/hardware/pcscd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pcscd.nix)

## `services.pcscd.plugins`

Plugin packages to be used for PCSC-Lite.

**Type:** `list of package`

**Default:**

```nix
[ pkgs.ccid ]
```

**Example:**

```nix
[ pkgs.pcsc-cyberjack ]
```

**Declared in:** [nixos/modules/services/hardware/pcscd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pcscd.nix)

## `services.pcscd.readerConfigs`

Configuration for devices that aren't hotpluggable.

See `reader.conf(5)` for valid options.

**Type:** `list of strings concatenated with "\n"`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  ''
    FRIENDLYNAME      "Some serial reader"
    DEVICENAME        /dev/ttyS0
    LIBPATH           /path/to/serial_reader.so
    CHANNELID         1
  ''
]
```

**Declared in:** [nixos/modules/services/hardware/pcscd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pcscd.nix)
