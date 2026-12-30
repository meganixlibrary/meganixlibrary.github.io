---
title: "boot.loader.grub"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.loader.grub"
license: "MIT"
options: 50
part_of: "boot/loader.md"
---

# boot.loader.grub

## `boot.loader.grub.enable`

Whether to enable the GNU GRUB boot loader.

**Type:** `boolean`

**Default:**

```nix
!config.boot.isContainer
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.enableCryptodisk`

Enable support for encrypted partitions. GRUB should automatically unlock the correct encrypted partition and look for filesystems.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.backgroundColor`

Background color to be used for GRUB to fill the areas the image isn't filling.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#7EBAE4"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.configurationLimit`

Maximum of configurations in boot menu. GRUB has problems when there are too many entries.

**Type:** `signed integer`

**Default:**

```nix
100
```

**Example:**

```nix
120
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.configurationName`

GRUB entry name instead of default.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Stable 2.6.21"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.copyKernels`

Whether the GRUB menu builder should copy kernels and initial ramdisks to /boot. This is done automatically if /boot is on a different partition than /.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.default`

Index of the default menu item to be booted. Can also be set to "saved", which will make GRUB select the menu item that was used at the last boot.

**Type:** `signed integer or string`

**Default:**

```nix
"0"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.device`

The device on which the GRUB boot loader will be installed. The special value `nodev` means that a GRUB boot menu will be generated, but GRUB itself will not actually be installed. To install GRUB on multiple devices, use `boot.loader.grub.devices`.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/dev/disk/by-id/wwn-0x500001234567890a"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.devices`

The devices on which the boot loader, GRUB, will be installed. Can be used instead of `device` to install GRUB onto multiple devices.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/dev/disk/by-id/wwn-0x500001234567890a"
]
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.efiInstallAsRemovable`

Whether to invoke `grub-install` with `--removable`.

Unless you turn this on, GRUB will install itself somewhere in `boot.loader.efi.efiSysMountPoint` (exactly where depends on other config variables). If you've set `boot.loader.efi.canTouchEfiVariables` *AND* you are currently booted in UEFI mode, then GRUB will use `efibootmgr` to modify the boot order in the EFI variables of your firmware to include this location. If you are *not* booted in UEFI mode at the time GRUB is being installed, the NVRAM will not be modified, and your system will not find GRUB at boot time. However, GRUB will still return success so you may miss the warning that gets printed ("`efibootmgr: EFI variables are not supported on this system.`").

If you turn this feature on, GRUB will install itself in a special location within `efiSysMountPoint` (namely `EFI/boot/boot$arch.efi`) which the firmwares are hardcoded to try first, regardless of NVRAM EFI variables.

To summarize, turn this on if:

- You are installing NixOS and want it to boot in UEFI mode, but you are currently booted in legacy mode
- You want to make a drive that will boot regardless of the NVRAM state of the computer (like a USB "removable" drive)
- You simply dislike the idea of depending on NVRAM state to make your drive bootable

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.efiSupport`

Whether GRUB should be built with EFI support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.entryOptions`

Options applied to the primary NixOS menu entry.

**Type:** `null or string`

**Default:**

```nix
"--class nixos --unrestricted"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.extraConfig`

Additional GRUB commands inserted in the configuration file just before the menu entries.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  serial --unit=0 --speed=115200 --word=8 --parity=no --stop=1
  terminal_input --append serial
  terminal_output --append serial
''
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.extraEntries`

Any additional entries you want added to the GRUB boot menu.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  # GRUB 2 example
  menuentry "Windows 7" {
    chainloader (hd0,4)+1
  }
  
  # GRUB 2 with UEFI example, chainloading another distro
  menuentry "Fedora" {
    set root=(hd1,1)
    chainloader /efi/fedora/grubx64.efi
  }
''
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.extraEntriesBeforeNixOS`

Whether extraEntries are included before the default option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.extraFiles`

A set of files to be copied to `/boot`. Each attribute name denotes the destination file name in `/boot`, while the corresponding attribute value specifies the source file.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "memtest.bin" = pkgs.memtest86plus.efi; }
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.extraGrubInstallArgs`

Additional arguments passed to `grub-install`.

A use case for this is to build specific GRUB2 modules directly into the GRUB2 kernel image, so that they are available and activated even in the `grub rescue` shell.

They are also necessary when the BIOS/UEFI is bugged and cannot correctly read large disks (e.g. above 2 TB), so GRUB2's own `nativedisk` and related modules can be used to use its own disk drivers. The example shows one such case. This is also useful for booting from USB. See the [ GRUB source code ](https://git.savannah.gnu.org/cgit/grub.git/tree/grub-core/commands/nativedisk.c?h=grub-2.04#n326) for which disk modules are available.

The list elements are passed directly as `argv` arguments to the `grub-install` program, in order.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--modules=nativedisk ahci pata part_gpt part_msdos diskfilter mdraid1x lvm ext2"
]
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.extraInstallCommands`

Additional shell commands inserted in the bootloader installer script after generating menu entries.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  # the example below generates detached signatures that GRUB can verify
  # https://www.gnu.org/software/grub/manual/grub/grub.html#Using-digital-signatures
  ''${pkgs.findutils}/bin/find /boot -not -path "/boot/efi/*" -type f -name '*.sig' -delete
  old_gpg_home=$GNUPGHOME
  export GNUPGHOME="$(mktemp -d)"
  ''${pkgs.gnupg}/bin/gpg --import ''${priv_key} > /dev/null 2>&1
  ''${pkgs.findutils}/bin/find /boot -not -path "/boot/efi/*" -type f -exec ''${pkgs.gnupg}/bin/gpg --detach-sign "{}" \; > /dev/null 2>&1
  rm -rf $GNUPGHOME
  export GNUPGHOME=$old_gpg_home
''
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.extraPerEntryConfig`

Additional GRUB commands inserted in the configuration file at the start of each NixOS menu entry.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"root (hd0)"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.extraPrepareConfig`

Additional bash commands to be run at the script that prepares the GRUB menu entries.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.font`

Path to a TrueType, OpenType, or pf2 font to be used by Grub.

**Type:** `null or absolute path`

**Default:**

```nix
"${pkgs.grub2}/share/grub/unicode.pf2"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.fontSize`

Font size for the grub menu. Ignored unless `font` is set to a ttf or otf font.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
16
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.forceInstall`

Whether to try and forcibly install GRUB even if problems are detected. It is not recommended to enable this unless you know what you are doing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.forcei686`

Whether to force the use of a ia32 boot loader on x64 systems. Required to install and run NixOS on 64bit x86 systems with 32bit (U)EFI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.fsIdentifier`

Determines how GRUB will identify devices when generating the configuration file. A value of uuid / label signifies that grub will always resolve the uuid or label of the device before using it in the configuration. A value of provided means that GRUB will use the device name as show in `df` or `mount`. Note, zfs zpools / datasets are ignored and will always be mounted using their labels.

**Type:** `one of "uuid", "label", "provided"`

**Default:**

```nix
"uuid"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.gfxmodeBios`

The gfxmode to pass to GRUB when loading a graphical boot interface under BIOS.

**Type:** `string`

**Default:**

```nix
"1024x768"
```

**Example:**

```nix
"auto"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.gfxmodeEfi`

The gfxmode to pass to GRUB when loading a graphical boot interface under EFI.

**Type:** `string`

**Default:**

```nix
"auto"
```

**Example:**

```nix
"1024x768"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.gfxpayloadBios`

The gfxpayload to pass to GRUB when loading a graphical boot interface under BIOS.

**Type:** `string`

**Default:**

```nix
"text"
```

**Example:**

```nix
"keep"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.gfxpayloadEfi`

The gfxpayload to pass to GRUB when loading a graphical boot interface under EFI.

**Type:** `string`

**Default:**

```nix
"keep"
```

**Example:**

```nix
"text"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.ipxe`

Set of iPXE scripts available for booting from the GRUB boot menu.

**Type:** `attribute set of (absolute path or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ demo = ''
    #!ipxe
    dhcp
    chain http://boot.ipxe.org/demo/boot.php
  '';
}
```

**Declared in:** [nixos/modules/system/boot/loader/grub/ipxe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/ipxe.nix)

## `boot.loader.grub.memtest86.enable`

Make Memtest86+, a memory testing program, available from the GRUB boot menu.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/memtest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/memtest.nix)

## `boot.loader.grub.memtest86.params`

Parameters added to the Memtest86+ command line. As of memtest86+ 5.01 the following list of (apparently undocumented) parameters are accepted:

- `console=...`, set up a serial console. Examples: `console=ttyS0`, `console=ttyS0,9600` or `console=ttyS0,115200n8`.

- `btrace`, enable boot trace.

- `maxcpus=N`, limit number of CPUs.

- `onepass`, run one pass and exit if there are no errors.

- `tstlist=...`, list of tests to run. Example: `0,1,2`.

- `cpumask=...`, set a CPU mask, to select CPUs to use for testing.

This list of command line options was obtained by reading the Memtest86+ source code.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "console=ttyS0,115200"
]
```

**Declared in:** [nixos/modules/system/boot/loader/grub/memtest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/memtest.nix)

## `boot.loader.grub.mirroredBoots`

Mirror the boot configuration to multiple partitions and install grub to the respective devices corresponding to those partitions.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    devices = [
      "/dev/disk/by-id/wwn-0x500001234567890a"
    ];
    path = "/boot1";
  }
  {
    devices = [
      "/dev/disk/by-id/wwn-0x500009876543210a"
    ];
    path = "/boot2";
  }
]
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.mirroredBoots.*.devices`

The path to the devices which will have the GRUB MBR written. Note these are typically device paths and not paths to partitions.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/dev/disk/by-id/wwn-0x500001234567890a"
  "/dev/disk/by-id/wwn-0x500009876543210a"
]
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.mirroredBoots.*.efiBootloaderId`

The id of the bootloader to store in efi nvram. The default is to name it NixOS and append the path or efiSysMountPoint. This is only used if `boot.loader.efi.canTouchEfiVariables` is true.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"NixOS-fsid"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.mirroredBoots.*.efiSysMountPoint`

The path to the efi system mount point. Usually this is the same partition as the above path and can be left as null.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/boot1/efi"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.mirroredBoots.*.path`

The path to the boot directory where GRUB will be written. Generally this boot path should double as an EFI path.

**Type:** `string`

**Example:**

```nix
"/boot1"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.splashImage`

Background image used for GRUB. Set to `null` to run GRUB in text mode.

> **Note:** File must be one of .png, .tga, .jpg, or .jpeg. JPEG images must not be progressive. The image will be scaled if necessary to fit the screen.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./my-background.png
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.splashMode`

Whether to stretch the image or show the image in the top-left corner unstretched.

**Type:** `one of "normal", "stretch"`

**Default:**

```nix
"stretch"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.storePath`

Path to the Nix store when looking for kernels at boot. Only makes sense when copyKernels is false.

**Type:** `string`

**Default:**

```nix
"/nix/store"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.subEntryOptions`

Options applied to the secondary NixOS submenu entry.

**Type:** `null or string`

**Default:**

```nix
"--class nixos"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.theme`

Path to the grub theme to be used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.kdePackages.breeze-grub}/grub/themes/breeze"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.timeoutStyle`

- `menu` shows the menu.
- `countdown` uses a text-mode countdown.
- `hidden` hides GRUB entirely.

When using a theme, the default value (`menu`) is appropriate for the graphical countdown.

When attempting to do flicker-free boot, `hidden` should be used.

See the [GRUB documentation section about `timeout_style`](https://www.gnu.org/software/grub/manual/grub/html_node/timeout.html).

> **Note:** If this option is set to ‘countdown’ or ‘hidden’ \[...\] and ESC or F4 are pressed, or SHIFT is held down during that time, it will display the menu and wait for input.

From: [Simple configuration handling page, under GRUB_TIMEOUT_STYLE](https://www.gnu.org/software/grub/manual/grub/html_node/Simple-configuration.html).

**Type:** `one of "menu", "countdown", "hidden"`

**Default:**

```nix
"menu"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.useOSProber`

If set to true, append entries for other OSs detected by os-prober.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.users`

User accounts for GRUB. When specified, the GRUB command line and all boot options except the default are password-protected. All passwords and hashes provided will be stored in /boot/grub/grub.cfg, and will be visible to any local user who can read this file. Additionally, any passwords and hashes provided directly in a Nix configuration (as opposed to external files) will be copied into the Nix store, and will be visible to all local users.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  root = {
    hashedPasswordFile = "/path/to/file";
  };
}
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.users.<name>.hashedPassword`

Specifies the password hash for the account, generated with grub-mkpasswd-pbkdf2. This hash will be copied to the Nix store, and will be visible to all local users.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"grub.pbkdf2.sha512.10000.674DFFDEF76E13EA...2CC972B102CF4355"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.users.<name>.hashedPasswordFile`

Specifies the path to a file containing the password hash for the account, generated with grub-mkpasswd-pbkdf2. This hash will be stored in /boot/grub/grub.cfg, and will be visible to any local user who can read this file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/file"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.users.<name>.password`

Specifies the clear text password for the account. This password will be copied to the Nix store, and will be visible to all local users.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Pa$$w0rd!"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.users.<name>.passwordFile`

Specifies the path to a file containing the clear text password for the account. This password will be stored in /boot/grub/grub.cfg, and will be visible to any local user who can read this file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/file"
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)

## `boot.loader.grub.zfsSupport`

Whether GRUB should be built against libzfs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/grub/grub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/grub/grub.nix)
