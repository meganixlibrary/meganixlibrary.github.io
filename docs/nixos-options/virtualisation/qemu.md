---
title: "virtualisation.qemu"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.qemu"
license: "MIT"
options: 16
---

# virtualisation.qemu

## `virtualisation.qemu.enableSharedMemory`

Enable shared memory

**Type:** `boolean`

**Default:**

```nix
hostPkgs.stdenv.hostPlatform.isLinux
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.package`

QEMU package to use.

**Type:** `package`

**Default:**

```nix
if hostPkgs.stdenv.hostPlatform.qemuArch == pkgs.stdenv.hostPlatform.qemuArch then config.virtualisation.host.pkgs.qemu_kvm else config.virtualisation.host.pkgs.qemu
```

**Example:**

```nix
pkgs.qemu_test
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.consoles`

The output console devices to pass to the kernel command line via the `console` parameter, the primary console is the last item of this list.

By default it enables both serial console and `tty0`. The preferred console (last one) is based on the value of [`virtualisation.graphics`](../virtualisation.md#virtualisationgraphics).

**Type:** `list of string`

**Default:**

```nix
[
  "ttyS0,115200n8"
  "tty0"
]
```

**Example:**

```nix
[
  "tty1"
]
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.diskInterface`

The interface used for the virtual hard disks.

**Type:** `one of "virtio", "scsi", "ide"`

**Default:**

```nix
"virtio"
```

**Example:**

```nix
"scsi"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.drives`

Drives passed to qemu.

**Type:** `list of (submodule)`

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.drives.*.deviceExtraOpts`

Extra options passed to device flag.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.drives.*.driveExtraOpts`

Extra options passed to drive flag.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.drives.*.file`

The file image used for this drive.

**Type:** `string`

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.drives.*.name`

A name for the drive. Must be unique in the drives list. Not passed to qemu.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.firmware.enable`

Whether to enable QEMU firmware descriptors in `/etc/qemu/firmware`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-firmware.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-firmware.nix)

## `virtualisation.qemu.firmware.packages`

Packages providing QEMU firmware descriptors under `share/qemu/firmware`, following the QEMU firmware interop convention (see `docs/interop/firmware.json` in the QEMU source tree). The descriptors are merged and linked to `/etc/qemu/firmware`, where tools like `systemd-vmspawn` discover the firmware available for running virtual machines.

The default exposes the descriptors of the firmware images bundled with QEMU. Note that setting this option replaces the default, so include `pkgs.qemu` when adding further firmware.

**Type:** `list of package`

**Default:**

```nix
[ pkgs.qemu ]
```

**Example:**

```nix
[ pkgs.qemu pkgs.OVMF-amdsev.fd ]
```

**Declared in:** [nixos/modules/virtualisation/qemu-firmware.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-firmware.nix)

## `virtualisation.qemu.forceAccel`

Whether to force the use of hardware-accelerated virtualisation. When enabled, QEMU will not fall back to the slower software emulation (TCG) and will instead error out if the accelerator is not available.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.guestAgent.enable`

Enable the Qemu guest agent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.networkingOptions`

Networking-related command-line options that should be passed to qemu. The default is to use userspace networking (SLiRP). See the [QEMU Wiki on Networking](https://wiki.qemu.org/Documentation/Networking) for details.

If you override this option, be advised to keep `${QEMU_NET_OPTS:+,$QEMU_NET_OPTS}` (as seen in the example) to keep the default runtime behaviour.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-net nic,netdev=user.0,model=virtio"
  "-netdev user,id=user.0,\${QEMU_NET_OPTS:+,$QEMU_NET_OPTS}"
]
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.options`

Options passed to QEMU. See [QEMU User Documentation](https://www.qemu.org/docs/master/system/qemu-manpage) for a complete list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-vga std"
]
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.qemu.virtioKeyboard`

Enable the virtio-keyboard device.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)
