---
title: "boot.loader"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.loader"
license: "MIT"
options: 89
---

# boot.loader

**Parts of this page:**

- [boot.loader.grub](loader/grub.md): 50 options

## `boot.loader.efi.canTouchEfiVariables`

Whether the installation process is allowed to modify EFI boot variables.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/efi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/efi.nix)

## `boot.loader.efi.efiSysMountPoint`

Where the EFI System Partition is mounted.

**Type:** `string`

**Default:**

```nix
"/boot"
```

**Declared in:** [nixos/modules/system/boot/loader/efi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/efi.nix)

## `boot.loader.external.enable`

Whether to enable using an external tool to install your bootloader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/external/external.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/external/external.nix)

## `boot.loader.external.installHook`

The full path to a program of your choosing which performs the bootloader installation process.

The program will be called with an argument pointing to the output of the system's toplevel.

**Type:** `absolute path`

**Declared in:** [nixos/modules/system/boot/loader/external/external.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/external/external.nix)

## `boot.loader.generationsDir.enable`

Whether to create symlinks to the system generations under `/boot`. When enabled, `/boot/default/kernel`, `/boot/default/initrd`, etc., are updated to point to the current generation's kernel image, initial RAM disk, and other bootstrap files.

This optional is not necessary with boot loaders such as GNU GRUB for which the menu is updated to point to the latest bootstrap files. However, it is needed for U-Boot on platforms where the boot command line is stored in flash memory rather than in a menu file.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/generations-dir/generations-dir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/generations-dir/generations-dir.nix)

## `boot.loader.generationsDir.copyKernels`

Whether to copy the necessary boot files into /boot, so /nix/store is not needed by the boot loader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/generations-dir/generations-dir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/generations-dir/generations-dir.nix)

## `boot.loader.generic-extlinux-compatible.enable`

Whether to generate an extlinux-compatible configuration file under `/boot/extlinux.conf`. For instance, U-Boot's generic distro boot support uses this file format.

See [U-boot's documentation](https://u-boot.readthedocs.io/en/latest/develop/distro.html) for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/generic-extlinux-compatible](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/generic-extlinux-compatible)

## `boot.loader.generic-extlinux-compatible.configurationLimit`

Maximum number of configurations in the boot menu.

**Type:** `signed integer`

**Default:**

```nix
20
```

**Example:**

```nix
10
```

**Declared in:** [nixos/modules/system/boot/loader/generic-extlinux-compatible](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/generic-extlinux-compatible)

## `boot.loader.generic-extlinux-compatible.mirroredBoots`

Mirror the boot configuration to multiple paths.

**Type:** `list of (submodule)`

**Default:**

```nix
[
  {
    path = "/boot";
  }
]
```

**Example:**

```nix
[
  {
    path = "/boot1";
  }
  {
    path = "/boot2";
  }
]
```

**Declared in:** [nixos/modules/system/boot/loader/generic-extlinux-compatible](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/generic-extlinux-compatible)

## `boot.loader.generic-extlinux-compatible.mirroredBoots.*.path`

The path to the boot directory where the extlinux-compatible configuration files will be written.

**Type:** `string`

**Example:**

```nix
"/boot1"
```

**Declared in:** [nixos/modules/system/boot/loader/generic-extlinux-compatible](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/generic-extlinux-compatible)

## `boot.loader.generic-extlinux-compatible.populateCmd`

Contains the builder command used to populate an image, honoring all options except the `-c <path-to-default-configuration>` argument. Useful to have for sdImage.populateRootCommands

**Type:** `string` (read only)

**Declared in:** [nixos/modules/system/boot/loader/generic-extlinux-compatible](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/generic-extlinux-compatible)

## `boot.loader.generic-extlinux-compatible.useGenerationDeviceTree`

Whether to generate Device Tree-related directives in the extlinux configuration.

When enabled, the bootloader will attempt to load the device tree binaries from the generation's kernel.

Note that this affects all generations, regardless of the setting value used in their configurations.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/generic-extlinux-compatible](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/generic-extlinux-compatible)

## `boot.loader.initScript.enable`

Some systems require a /sbin/init script which is started. Or having it makes starting NixOS easier. This applies to some kind of hosting services and user mode linux.

Additionally this script will create /boot/init-other-configurations-contents.txt containing contents of remaining configurations. You can copy paste them into /sbin/init manually running a rescue system or such.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/init-script/init-script.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/init-script/init-script.nix)

## `boot.loader.limine.enable`

Whether to enable the Limine Bootloader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.enableEditor`

Whether to allow editing the boot entries before booting them. It is recommended to set this to false, as it allows gaining root access by passing `init=/bin/sh` as a kernel parameter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.package`

The limine package to use.

**Type:** `package`

**Default:**

```nix
pkgs.limine
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.additionalFiles`

A set of files to be copied to `/boot`. Each attribute name denotes the destination file name in `/boot`, while the corresponding attribute value specifies the source file.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "efi/memtest86/memtest86.efi" = "${pkgs.memtest86-efi}/BOOTX64.efi"; }
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.biosDevice`

Device to install the BIOS version of limine on.

**Type:** `string`

**Default:**

```nix
"nodev"
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.biosSupport`

Whether or not to install limine for BIOS.

**Type:** `boolean`

**Default:**

```nix
!config.boot.loader.limine.efiSupport && pkgs.stdenv.hostPlatform.isx86
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.efiInstallAsRemovable`

Whether or not to install the limine EFI files as removable.

See [`boot.loader.grub.efiInstallAsRemovable`](loader/grub.md#bootloadergrubefiinstallasremovable)

**Type:** `boolean`

**Default:**

```nix
!config.boot.loader.efi.canTouchEfiVariables
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.efiSupport`

Whether or not to install the limine EFI files.

**Type:** `boolean`

**Default:**

```nix
pkgs.stdenv.hostPlatform.isEfi
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.enrollConfig`

Whether or not to enroll the config. Only works on EFI!

**Type:** `boolean`

**Default:**

```nix
boot.loader.limine.panicOnChecksumMismatch
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.extraConfig`

A string which is prepended to limine.conf. The config format can be found [here](https://github.com/limine-bootloader/limine/blob/trunk/CONFIG.md).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
serial: yes
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.extraEntries`

A string which is appended to the end of limine.conf. The config format can be found [here](https://github.com/limine-bootloader/limine/blob/trunk/CONFIG.md).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
/memtest86
  protocol: chainload
  path: boot():///efi/memtest86/memtest86.efi
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.extraInstallCommands`

Additional shell commands inserted in the bootloader installer script after generating menu entries. It can be used to expand on extra boot entries that cannot incorporate certain pieces of information (such as the resulting `init=` kernel parameter).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.force`

Force installation even if the safety checks fail, use absolutely only if necessary!

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.maxGenerations`

Maximum number of latest generations in the boot menu. Useful to prevent boot partition of running out of disk space. `null` means no limit i.e. all generations that were not garbage collected yet.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
50
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.panicOnChecksumMismatch`

Whether or not checksum validation failure should be a fatal error at boot time.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.partitionIndex`

The 1-based index of the dedicated partition for limine's second stage.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.resolution`

The framebuffer resolution to set when booting Linux entries. This controls the GOP mode that Limine sets before handing off to the kernel, which affects early boot graphics (e.g., simpledrm, efifb).

Format: `<width>x<height>` or `<width>x<height>x<bpp>`. If bpp is omitted, defaults to 32.

Note: Refresh rate is not supported because the UEFI GOP protocol only defines framebuffer dimensions and pixel format, not display timing. Refresh rate is determined later by the GPU driver based on EDID.

This is distinct from [`boot.loader.limine.style.interface.resolution`](#bootloaderliminestyleinterfaceresolution) which only affects the Limine bootloader's own menu interface.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1920x1080x32"
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.secureBoot.enable`

Whether to use sign the limine binary with sbctl.

> **Note:** This requires you to already have generated the keys and enrolled them with `sbctl`.
>
> To create keys use `sbctl create-keys`.
>
> To enroll them first reset secure boot to "Setup Mode". This is device specific. Then enroll them using `sbctl enroll-keys -m -f`.
>
> You can now rebuild your system with this option enabled.
>
> Afterwards turn setup mode off and enable secure boot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.secureBoot.autoEnrollKeys.enable`

Enroll automatically generated keys

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.secureBoot.autoEnrollKeys.extraArgs`

Extra arguments passed to sbctl

**Type:** `list of string`

**Default:**

```nix
[
  "--microsoft"
  "--firmware-builtin"
]
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.secureBoot.autoGenerateKeys`

Generate keys automatically when none exists during bootloader installation

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.secureBoot.sbctl`

The sbctl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sbctl
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.secureBoot.signAdditionalFiles.enable`

Whether to sign the files listed in [`boot.loader.limine.additionalFiles`](#bootloaderlimineadditionalfiles) with `sbctl` `sign` while installing the bootloader.

Files referenced by [`boot.loader.limine.extraEntries`](#bootloaderlimineextraentries) are executed by Limine itself and therefore have to be signed for Secure Boot to allow booting them.

Only PE/COFF images can be signed. Files which are not detected as such, e.g. firmware modules or other data files, are left untouched automatically and do not need to be listed in [`boot.loader.limine.secureBoot.signAdditionalFiles.skip`](#bootloaderliminesecurebootsignadditionalfilesskip).

**Type:** `boolean`

**Default:**

```nix
boot.loader.limine.secureBoot.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.secureBoot.signAdditionalFiles.skip`

Destination paths, relative to `/boot`, of files listed in [`boot.loader.limine.additionalFiles`](#bootloaderlimineadditionalfiles) which must not be signed, even if they are signable PE/COFF images. This is meant for files which are already signed by their vendor and should keep their original signature.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "efi/memtest86/memtest86.efi" ]
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.backdrop`

Color to fill the rest of the screen with when wallpaper_style is centered in RRGGBB format.

**Type:** `null or string`

**Default:**

`2F302F` for the default wallpaper, `null` otherwise.

**Example:**

```nix
"7EBAE4"
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.enable`

Whether to enable the graphical terminal. Set it to false to force text mode.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.background`

Text background color (TTRRGGBB). TT is transparency.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.brightBackground`

Text background bright color (RRGGBB).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.brightForeground`

Text foreground bright color (RRGGBB).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.brightPalette`

A semicolon-separated array of 8 colors in the format RRGGBB: dark gray, bright red, bright green, yellow, bright blue, bright magenta, bright cyan, and white.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.font.scale`

The scale of the font in the format \<width>x\<height>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
2x2
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.font.spacing`

The horizontal spacing between characters in pixels.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.foreground`

Text foreground color (RRGGBB).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.margin`

The amount of margin around the terminal.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.marginGradient`

The thickness in pixels for the margin around the terminal.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.graphicalTerminal.palette`

A semicolon-separated array of 8 colors in the format RRGGBB: black, red, green, brown, blue, magenta, cyan, and gray.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.interface.branding`

The title at the top of the screen.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.interface.brandingColor`

Color of the title at the top of the screen in RRGGBB format (Limine defaults to #00AAAA (cyan)).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.interface.helpColor`

Color of the help text displayed beside keybinds in RRGGBB format (Limine defaults to #00AA00 (dark green)).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.interface.helpColorBright`

Color of the bright help text used for the auto-boot countdown digit in RRGGBB format (Limine defaults to #55FF55 (bright green)).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.interface.helpHidden`

Whether or not to hide the keybinds at the top of the screen.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.interface.resolution`

The resolution of the interface.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.wallpaperStyle`

How the wallpaper should be fit to the screen.

**Type:** `one of "centered", "stretched", "tiled"`

**Default:**

```nix
"stretched"
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.style.wallpapers`

A list of wallpapers. If more than one is specified, a random one will be selected at boot.

**Type:** `list of absolute path`

**Default:**

```nix
[ pkgs.nixos-artwork.wallpapers.simple-dark-gray-bootloader.gnomeFilePath ]
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.limine.validateChecksums`

Whether to validate file checksums before booting.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/limine/limine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/limine/limine.nix)

## `boot.loader.refind.enable`

Whether to enable the rEFInd boot loader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/refind/refind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/refind/refind.nix)

## `boot.loader.refind.package`

The refind package to use.

**Type:** `package`

**Default:**

```nix
pkgs.refind
```

**Declared in:** [nixos/modules/system/boot/loader/refind/refind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/refind/refind.nix)

## `boot.loader.refind.additionalFiles`

A set of files to be copied to `/boot`. Each attribute name denotes the destination file name in `/boot`, while the corresponding attribute value specifies the source file.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "efi/memtest86/memtest86.efi" = "${pkgs.memtest86-efi}/BOOTX64.efi"; }
```

**Declared in:** [nixos/modules/system/boot/loader/refind/refind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/refind/refind.nix)

## `boot.loader.refind.efiInstallAsRemovable`

Whether or not to install the rEFInd EFI files as removable.

See [`boot.loader.grub.efiInstallAsRemovable`](loader/grub.md#bootloadergrubefiinstallasremovable)

**Type:** `boolean`

**Default:**

```nix
!config.boot.loader.efi.canTouchEfiVariables
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/refind/refind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/refind/refind.nix)

## `boot.loader.refind.extraConfig`

A string which is prepended to refind.conf.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/loader/refind/refind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/refind/refind.nix)

## `boot.loader.refind.maxGenerations`

Maximum number of latest generations in the boot menu. Useful to prevent boot partition of running out of disk space. `null` means no limit i.e. all generations that were not garbage collected yet.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
50
```

**Declared in:** [nixos/modules/system/boot/loader/refind/refind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/refind/refind.nix)

## `boot.loader.systemd-boot.enable`

Whether to enable the systemd-boot (formerly gummiboot) EFI boot manager. For more information about systemd-boot: <https://www.freedesktop.org/wiki/Software/systemd/systemd-boot/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.bootCounting.enable`

Whether to enable [Automatic Boot Assessment](https://systemd.io/AUTOMATIC_BOOT_ASSESSMENT/).

New boot entries are written with a boot counter in the file name. On each boot, systemd-boot decrements the counter; once the booted system reaches `boot-complete.target`, `systemd-bless-boot.service` removes the counter and marks the entry as good. An entry whose counter reaches zero is considered bad and will be skipped in favour of an older generation .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.bootCounting.tries`

Number of boot attempts a freshly written entry is given before it is considered bad.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.configurationLimit`

Maximum number of latest generations in the boot menu. Useful to prevent boot partition running out of disk space.

`null` means no limit i.e. all generations that have not been garbage collected yet.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
120
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.consoleMode`

The resolution of the console. The following values are valid:

- `"0"`: Standard UEFI 80x25 mode
- `"1"`: 80x50 mode, not supported by all devices
- `"2"`: The first non-standard mode provided by the device firmware, if any
- `"5"`: Applicable for SteamDeck where this mode represent horizontal mode
- `"auto"`: Pick a suitable mode automatically using heuristics
- `"max"`: Pick the highest-numbered available mode
- `"keep"`: Keep the mode selected by firmware (the default)

**Type:** `one of "0", "1", "2", "5", "auto", "max", "keep"`

**Default:**

```nix
"keep"
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.editor`

Whether to allow editing the kernel command-line before boot. It is recommended to set this to false, as it allows gaining root access by passing init=/bin/sh as a kernel parameter. However, it is enabled by default for backwards compatibility.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.edk2-uefi-shell.enable`

Make the EDK2 UEFI Shell available from the systemd-boot menu. It can be used to manually boot other operating systems or for debugging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.edk2-uefi-shell.sortKey`

`systemd-boot` orders the menu entries by their sort keys, so if you want something to appear after all the NixOS entries, it should start with `o` or onwards.

See also [`boot.loader.systemd-boot.sortKey`](#bootloadersystemd-bootsortkey)..

**Type:** `string`

**Default:**

```nix
"o_edk2-uefi-shell"
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.extraEntries`

Any additional entries you want added to the `systemd-boot` menu. These entries will be copied to `$BOOT/loader/entries`. Each attribute name denotes the destination file name, and the corresponding attribute value is the contents of the entry.

To control the ordering of the entry in the boot menu, use the sort-key field, see <https://uapi-group.org/specifications/specs/boot_loader_specification/#sorting> and [`boot.loader.systemd-boot.sortKey`](#bootloadersystemd-bootsortkey).

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "memtest86.conf" = ''
  title Memtest86+
  efi /efi/memtest86/memtest.efi
  sort-key z_memtest
''; }
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.extraFiles`

A set of files to be copied to `$BOOT`. Each attribute name denotes the destination file name in `$BOOT`, while the corresponding attribute value specifies the source file.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "efi/memtest86/memtest.efi" = pkgs.memtest86plus.efi; }
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.extraInstallCommands`

Additional shell commands inserted in the bootloader installer script after generating menu entries. It can be used to expand on extra boot entries that cannot incorporate certain pieces of information (such as the resulting `init=` kernel parameter).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  default_cfg=$(cat /boot/loader/loader.conf | grep default | awk '{print $2}')
  init_value=$(cat /boot/loader/entries/$default_cfg | grep init= | awk '{print $2}')
  sed -i "s|@INIT@|$init_value|g" /boot/custom/config_with_placeholder.conf
''
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.graceful`

Invoke `bootctl install` with the `--graceful` option, which ignores errors when EFI variables cannot be written or when the EFI System Partition cannot be found. Currently only applies to random seed operations.

Only enable this option if `systemd-boot` otherwise fails to install, as the scope or implication of the `--graceful` option may change in the future.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.installDeviceTree`

Install the devicetree blob specified by `config.hardware.deviceTree.name` to the ESP and instruct systemd-boot to pass this DTB to linux.

**Type:** `unspecified value`

**Default:**

```nix
"with config.hardware.deviceTree; enable && name != null"
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.memtest86.enable`

Make Memtest86+ available from the systemd-boot menu. Memtest86+ is a program for testing memory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.memtest86.sortKey`

`systemd-boot` orders the menu entries by their sort keys, so if you want something to appear after all the NixOS entries, it should start with `o` or onwards.

See also [`boot.loader.systemd-boot.sortKey`](#bootloadersystemd-bootsortkey).

**Type:** `string`

**Default:**

```nix
"o_memtest86"
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.netbootxyz.enable`

Make `netboot.xyz` available from the `systemd-boot` menu. `netboot.xyz` is a menu system that allows you to boot OS installers and utilities over the network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.netbootxyz.sortKey`

`systemd-boot` orders the menu entries by their sort keys, so if you want something to appear after all the NixOS entries, it should start with `o` or onwards.

See also [`boot.loader.systemd-boot.sortKey`](#bootloadersystemd-bootsortkey).

**Type:** `string`

**Default:**

```nix
"o_netbootxyz"
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.rebootForBitlocker`

Enable *EXPERIMENTAL* BitLocker support.

Try to detect BitLocker encrypted drives along with an active TPM. If both are found and Windows Boot Manager is selected in the boot menu, set the "BootNext" EFI variable and restart the system. The firmware will then start Windows Boot Manager directly, leaving the TPM PCRs in expected states so that Windows can unseal the encryption key.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.sortKey`

The sort key used for the NixOS bootloader entries. This key determines sorting relative to non-NixOS entries. See also <https://uapi-group.org/specifications/specs/boot_loader_specification/#sorting>

This option can also be used to control the sorting of NixOS specialisations.

By default, specialisations inherit the sort key of their parent generation and will have the same value for both the sort-key and the version (i.e. the generation number), systemd-boot will therefore sort them based on their file name, meaning that in your boot menu you will have each main generation directly followed by its specialisations sorted alphabetically by their names.

If you want a different ordering for a specialisation, you can override its sort-key which will cause the specialisation to be uncoupled from its parent generation. It will then be sorted by its new sort-key just like any other boot entry.

The sort-key is stored in the generation's bootspec, which means that generations keep their sort-keys even if the original definition of the generation was removed from the NixOS configuration. It also means that updating the sort-key will only affect new generations, while old ones will keep the sort-key that they were originally built with.

**Type:** `string`

**Default:**

```nix
"nixos"
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.windows`

Make Windows bootable from systemd-boot. This option is not necessary when Windows and NixOS use the same EFI System Partition (ESP). In that case, Windows will automatically be detected by systemd-boot.

However, if Windows is installed on a separate drive or ESP, you can use this option to add a menu entry for each installation manually.

The attribute name is used for the title of the menu entry and internal file names.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "10".efiDeviceHandle = "HD0c3";
  "11-ame" = {
    title = "Windows 11 Ameliorated Edition";
    efiDeviceHandle = "HD0b1";
  };
  "11-home" = {
    title = "Windows 11 Home";
    efiDeviceHandle = "FS1";
    sortKey = "z_windows";
  };
}
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.windows.<name>.efiDeviceHandle`

The device handle of the EFI System Partition (ESP) where the Windows bootloader is located. This is the device handle that the EDK2 UEFI Shell uses to load the bootloader.

To find this handle, follow these steps:

1.  Set [`boot.loader.systemd-boot.edk2-uefi-shell.enable`](#bootloadersystemd-bootedk2-uefi-shellenable) to `true`
2.  Run `nixos-rebuild boot`
3.  Reboot and select "EDK2 UEFI Shell" from the systemd-boot menu
4.  Run `map -c` to list all consistent device handles
5.  For each device handle (for example, `HD0c1`), run `ls HD0c1:\EFI`
6.  If the output contains the directory `Microsoft`, you might have found the correct device handle
7.  Run `HD0c1:\EFI\Microsoft\Boot\Bootmgfw.efi` to check if Windows boots correctly
8.  If it does, this device handle is the one you need (in this example, `HD0c1`)

This option is required, there is no useful default.

**Type:** `string`

**Example:**

```nix
"HD1b3"
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.windows.<name>.sortKey`

`systemd-boot` orders the menu entries by their sort keys, so if you want something to appear after all the NixOS entries, it should start with `o` or onwards.

See also [`boot.loader.systemd-boot.sortKey`](#bootloadersystemd-bootsortkey)..

**Type:** `string`

**Default:**

```nix
"attribute name of this entry, prefixed with \"o_windows_\""
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.windows.<name>.title`

The title of the boot menu entry.

**Type:** `string`

**Default:**

```nix
"attribute name of this entry, prefixed with \"Windows \""
```

**Example:**

```nix
"Michaelsoft Binbows"
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.systemd-boot.xbootldrMountPoint`

Where the XBOOTLDR partition is mounted.

If set, this partition will be used as \$BOOT to store boot loader entries and extra files instead of the EFI partition. As per the bootloader specification, it is recommended that the EFI and XBOOTLDR partitions be mounted at `/efi` and `/boot`, respectively.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/systemd-boot/systemd-boot.nix)

## `boot.loader.timeout`

Timeout (in seconds) until loader boots the default menu item. Use null if the loader menu should be displayed indefinitely.

**Type:** `null or signed integer`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/system/boot/loader/loader.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/loader/loader.nix)
