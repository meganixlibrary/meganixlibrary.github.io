---
title: "boot.initrd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.initrd"
license: "MIT"
options: 63
---

# boot.initrd

**Parts of this page:**

- [boot.initrd.systemd](initrd/systemd.md): 67 options

## `boot.initrd.enable`

Whether to enable the NixOS initial RAM disk (initrd). This may be needed to perform some initialisation tasks (like mounting network/encrypted file systems) before continuing the boot process.

**Type:** `boolean`

**Default:**

```nix
!config.boot.isContainer
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `boot.initrd.allowMissingModules`

Whether the initrd can be built even though modules listed in [`boot.initrd.kernelModules`](#bootinitrdkernelmodules) or [`boot.initrd.availableKernelModules`](#bootinitrdavailablekernelmodules) are missing from the kernel. This is useful when combining configurations that include a lot of modules, such as [`hardware.enableAllHardware`](../hardware.md#hardwareenableallhardware), with kernels that don't provide as many modules as typical NixOS kernels.

Note that enabling this is discouraged. Instead, try disabling individual modules by setting e.g. `boot.initrd.availableKernelModules.foo = lib.mkForce false;`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/kernel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/kernel.nix)

## `boot.initrd.availableKernelModules`

The set of kernel modules in the initial ramdisk used during the boot process. This set must include all modules necessary for mounting the root device. That is, it should include modules for the physical device (e.g., SCSI drivers) and for the file system (e.g., ext3). The set specified here is automatically closed under the module dependency relation, i.e., all dependencies of the modules list here are included automatically. The modules listed here are available in the initrd, but are only loaded on demand (e.g., the ext3 module is loaded automatically when an ext3 filesystem is mounted, and modules for PCI devices are loaded when they match the PCI ID of a device in your system). To force a module to be loaded, include it in [`boot.initrd.kernelModules`](#bootinitrdkernelmodules).

This can either be a list of modules, or an attrset. In an attrset, names that are set to `true` represent modules that will be included. Note that setting these names to `false` does not prevent the module from being loaded. For that, use [`boot.blacklistedKernelModules`](../boot.md#bootblacklistedkernelmodules).

**Type:** `(attribute set of boolean) or (list of string) convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
[
  "sata_nv"
  "ext3"
]
```

**Declared in:** [nixos/modules/system/boot/kernel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/kernel.nix)

## `boot.initrd.checkJournalingFS`

Whether to run `fsck` on journaling filesystems such as ext3.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `boot.initrd.clevis.enable`

Whether to enable Clevis in initrd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/clevis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/clevis.nix)

## `boot.initrd.clevis.package`

The clevis package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clevis
```

**Declared in:** [nixos/modules/system/boot/clevis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/clevis.nix)

## `boot.initrd.clevis.devices`

Encrypted devices that need to be unlocked at boot using Clevis

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/clevis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/clevis.nix)

## `boot.initrd.clevis.devices.<name>.secretFile`

Clevis JWE file used to decrypt the device at boot, in concert with the chosen pin (one of TPM2, Tang server, or SSS).

**Type:** `absolute path`

**Declared in:** [nixos/modules/system/boot/clevis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/clevis.nix)

## `boot.initrd.clevis.useTang`

Whether the Clevis JWE file used to decrypt the devices uses a Tang server as a pin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/clevis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/clevis.nix)

## `boot.initrd.clevisLuksAskpass.enable`

Whether to enable clevis-luks-askpass in initrd.

Watches for systemd password requests during boot and answers them using clevis tokens bound to LUKS headers. Runs in parallel with the interactive password prompt. If clevis cannot unlock a device (tang unreachable, no binding, etc.) the user can still type the passphrase.

Prerequisites:

- Bind clevis to each LUKS device: clevis luks bind -d /dev/xxx tang '{"url":"..."}'
- Configure networking in the initrd so tang servers are reachable .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/clevis-luks-askpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/clevis-luks-askpass.nix)

## `boot.initrd.clevisLuksAskpass.package`

The clevis package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clevis
```

**Declared in:** [nixos/modules/system/boot/clevis-luks-askpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/clevis-luks-askpass.nix)

## `boot.initrd.clevisLuksAskpass.useTang`

Whether the Clevis headers used to decrypt the devices uses a Tang server as a pin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/clevis-luks-askpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/clevis-luks-askpass.nix)

## `boot.initrd.compressor`

The compressor to use on the initrd image. May be any of:

- The name of one of the predefined compressors, see `pkgs/build-support/kernel/initrd-compressor-meta.nix` for the definitions.
- A function which, given the nixpkgs package set, returns the path to a compressor tool, e.g. `pkgs: "${pkgs.pigz}/bin/pigz"`
- (not recommended, because it does not work when cross-compiling) the full path to a compressor tool, e.g. `"${pkgs.pigz}/bin/pigz"`

The given program should read data from stdin and write it to stdout compressed.

**Type:** `string or function that evaluates to a(n) string`

**Default:**

`zstd` if the kernel supports it (5.9+), `gzip` if not

**Example:**

```nix
"xz"
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `boot.initrd.compressorArgs`

Arguments to pass to the compressor for the initrd image, or null to use the compressor's defaults.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `boot.initrd.extraFirmwarePaths`

Other firmware files (relative to `"${config.hardware.firmware}/lib/firmware"`) to include in the final initrd we are building.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `boot.initrd.includeDefaultModules`

This option, if set, adds a collection of default kernel modules to [`boot.initrd.availableKernelModules`](#bootinitrdavailablekernelmodules) and [`boot.initrd.kernelModules`](#bootinitrdkernelmodules).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/kernel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/kernel.nix)

## `boot.initrd.kernelModules`

Set of modules that are always loaded by the initrd.

This can either be a list of modules, or an attrset. In an attrset, names that are set to `true` represent modules that will be included. Note that setting these names to `false` does not prevent the module from being loaded. For that, use [`boot.blacklistedKernelModules`](../boot.md#bootblacklistedkernelmodules).

**Type:** `(attribute set of boolean) or (list of string) convertible to it`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/kernel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/kernel.nix)

## `boot.initrd.luks.cryptoModules`

A list of cryptographic kernel modules needed to decrypt the root device(s). The default includes all common modules.

**Type:** `list of string`

**Default:**

```nix
[
  "aes"
  "blowfish"
  "twofish"
  "serpent"
  "cbc"
  "xts"
  "lrw"
  "sha1"
  "sha256"
  "sha512"
  "af_alg"
  "algif_skcipher"
  "cryptd"
  "input_leds"
]
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices`

The encrypted disk that should be opened before the root filesystem is mounted. Both LVM-over-LUKS and LUKS-over-LVM setups are supported. The unencrypted devices can be accessed as `/dev/mapper/«name»`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  luksroot = {
    device = "/dev/disk/by-uuid/430e9eff-d852-4f68-aa3b-2fa3599ebe08";
  };
}
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.allowDiscards`

Whether to allow TRIM requests to the underlying device. This option has security implications; please read the LUKS documentation before activating it. This option is incompatible with authenticated encryption (dm-crypt stacked over dm-integrity).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.bypassWorkqueues`

Whether to bypass dm-crypt's internal read and write workqueues. Enabling this should improve performance on SSDs; see [here](https://wiki.archlinux.org/index.php/Dm-crypt/Specialties#Disable_workqueue_for_increased_solid_state_drive_(SSD)_performance) for more information. Needs Linux 5.9 or later.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.crypttabExtraOpts`

Extra options to append to the last column of the generated crypttab file.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "_netdev"
]
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.device`

Path of the underlying encrypted block device.

**Type:** `string`

**Example:**

```nix
"/dev/disk/by-uuid/430e9eff-d852-4f68-aa3b-2fa3599ebe08"
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.header`

The name of the file or block device that should be used as header for the encrypted device.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/root/header.img"
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.keyFile`

The name of the file (can be a raw device or a partition) that should be used as the decryption key for the encrypted device. If not specified, you will be prompted for a passphrase instead.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/dev/sdb1"
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.keyFileOffset`

The offset of the key file. Use this in combination with `keyFileSize` to use part of a file as key file (often the case if a raw device or partition is used as a key file). If not specified, the key begins at the first byte of `keyFile`.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
4096
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.keyFileSize`

The size of the key file. Use this if only the beginning of the key file should be used as a key (often the case if a raw device or partition is used as key file). If not specified, the whole `keyFile` will be used decryption, instead of just the first `keyFileSize` bytes.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
4096
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.keyFileTimeout`

The amount of time in seconds for a keyFile to appear before timing out and trying passwords.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.timeout`

The amount of time in seconds to wait on the passphrase prompt. If the timeout is reached, the system will power off.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
"{option}`boot.initrd.luks.timeout`"
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.devices.<name>.tryEmptyPassphrase`

If keyFile fails then try an empty passphrase first before prompting for password.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.mitigateDMAAttacks`

Unless enabled, encryption keys can be easily recovered by an attacker with physical access to any machine with PCMCIA, ExpressCard, ThunderBolt or FireWire port. More information is available at <https://en.wikipedia.org/wiki/DMA_attack>.

This option blacklists FireWire drivers, but doesn't remove them. You can manually load the drivers if you need to use a FireWire device, but don't forget to unload them!

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.luks.timeout`

The amount of time in seconds to wait on the passphrase prompt. If the timeout is reached, the system will power off.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/luksroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/luksroot.nix)

## `boot.initrd.network.enable`

Add network connectivity support to initrd. The network may be configured using the `ip` kernel parameter, as described in [the kernel documentation](https://www.kernel.org/doc/Documentation/filesystems/nfs/nfsroot.txt). Otherwise, if [`networking.useDHCP`](../networking.md#networkingusedhcp) is enabled, an IP address is acquired using DHCP.

You should add the module(s) required for your network card to boot.initrd.availableKernelModules. `lspci -v | grep -iA8 'network\|ethernet'` will tell you which.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/initrd-network.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-network.nix)

## `boot.initrd.network.flushBeforeStage2`

Whether to clear the configuration of the interfaces that were set up in the initrd right before stage 2 takes over. Stage 2 will do the regular network configuration based on the NixOS networking options.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/initrd-network.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-network.nix)

## `boot.initrd.network.ifstate.enable`

Whether to enable initrd networking using IfState.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ifstate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ifstate.nix)

## `boot.initrd.network.ifstate.package`

The initrd IfState package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ifstate.override { withConfigValidation = false; }
```

**Declared in:** [nixos/modules/services/networking/ifstate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ifstate.nix)

## `boot.initrd.network.ifstate.allowIfstateToDrasticlyIncreaseInitrdSize`

IfState in initrd drastically increases the size of initrd, your boot partition may be too small and/or you may have significantly fewer generations. By setting this option, you acknowledge this fact and keep it in mind when reporting issues.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ifstate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ifstate.nix)

## `boot.initrd.network.ifstate.cleanupSettings`

Content of IfState's initrd cleanup configuration file. See <https://ifstate.net/2.0/schema/> for details. This configuration gets applied before systemd switches to stage two. The goal is to deconfigurate the whole network in order to prevent access to services, before the firewall is configured. The stage two IfState configuration will start after the firewall is configured.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  interfaces = { };
}
```

**Declared in:** [nixos/modules/services/networking/ifstate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ifstate.nix)

## `boot.initrd.network.ifstate.settings`

Content of IfState's initrd configuration file. See <https://ifstate.net/2.2/schema/> for details.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/ifstate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ifstate.nix)

## `boot.initrd.network.openvpn.enable`

Starts an OpenVPN client during initrd boot. It can be used to e.g. remotely accessing the SSH service controlled by `boot.initrd.network.ssh` or other network services included. Service is killed when stage-1 boot is finished.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/initrd-openvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-openvpn.nix)

## `boot.initrd.network.openvpn.configuration`

The configuration file for OpenVPN.

> **Warning:** Unless your bootloader supports initrd secrets, this configuration is stored insecurely in the global Nix store.

**Type:** `absolute path`

**Example:**

```nix
./configuration.ovpn
```

**Declared in:** [nixos/modules/system/boot/initrd-openvpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-openvpn.nix)

## `boot.initrd.network.ssh.enable`

Start SSH service during initrd boot. It can be used to debug failing boot on a remote server, enter pasphrase for an encrypted partition etc. Service is killed when stage-1 boot is finished.

The sshd configuration is largely inherited from `services.openssh`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/initrd-ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-ssh.nix)

## `boot.initrd.network.ssh.authorizedKeyFiles`

Authorized keys taken from files for the root user on initrd. You can combine the `authorizedKeyFiles` and `authorizedKeys` options.

**Type:** `list of absolute path`

**Default:**

```nix
config.users.users.root.openssh.authorizedKeys.keyFiles
```

**Declared in:** [nixos/modules/system/boot/initrd-ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-ssh.nix)

## `boot.initrd.network.ssh.authorizedKeys`

Authorized keys for the root user on initrd. You can combine the `authorizedKeys` and `authorizedKeyFiles` options.

**Type:** `list of string`

**Default:**

```nix
config.users.users.root.openssh.authorizedKeys.keys
```

**Example:**

```nix
[
  "ssh-rsa AAAAB3NzaC1yc2etc/etc/etcjwrsh8e596z6J0l7 example@host"
  "ssh-ed25519 AAAAC3NzaCetcetera/etceteraJZMfk3QPfQ foo@bar"
]
```

**Declared in:** [nixos/modules/system/boot/initrd-ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-ssh.nix)

## `boot.initrd.network.ssh.extraConfig`

Verbatim contents of `sshd_config`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/initrd-ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-ssh.nix)

## `boot.initrd.network.ssh.hostKeys`

Specify SSH host keys to import into the initrd.

To generate keys, use `ssh-keygen(1)` as root:

```
ssh-keygen -t rsa -N "" -f /etc/secrets/initrd/ssh_host_rsa_key
ssh-keygen -t ed25519 -N "" -f /etc/secrets/initrd/ssh_host_ed25519_key
```

> **Warning:** Unless your bootloader supports initrd secrets, these keys are stored insecurely in the global Nix store. Do NOT use your regular SSH host private keys for this purpose or you'll expose them to regular users!
>
> Additionally, even if your initrd supports secrets, if you're using initrd SSH to unlock an encrypted disk then using your regular host keys exposes the private keys on your unencrypted boot partition.

**Type:** `list of (string or absolute path)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/etc/secrets/initrd/ssh_host_rsa_key"
  "/etc/secrets/initrd/ssh_host_ed25519_key"
]
```

**Declared in:** [nixos/modules/system/boot/initrd-ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-ssh.nix)

## `boot.initrd.network.ssh.ignoreEmptyHostKeys`

Allow leaving `config.boot.initrd.network.ssh.hostKeys` empty, to deploy ssh host keys out of band.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/initrd-ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-ssh.nix)

## `boot.initrd.network.ssh.port`

Port on which SSH initrd service should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
22
```

**Declared in:** [nixos/modules/system/boot/initrd-ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-ssh.nix)

## `boot.initrd.network.ssh.shell`

Login shell of the remote user. Can be used to limit actions user can do.

**Type:** `null or string`

**Default:**

```nix
"\"/bin/ash\""
```

**Declared in:** [nixos/modules/system/boot/initrd-ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/initrd-ssh.nix)

## `boot.initrd.nix-store-veritysetup.enable`

Whether to enable nix-store-veritysetup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/nix-store-veritysetup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/nix-store-veritysetup.nix)

## `boot.initrd.prepend`

Other initrd files to prepend to the final initrd we are building.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `boot.initrd.secrets`

Secrets to append to the initrd. The attribute name is the path the secret should have inside the initrd, the value is the path it should be copied from (or null for the same path inside and out).

Note that `nixos-rebuild switch` will generate the initrd also for past generations, so if secrets are moved or deleted you will also have to garbage collect the generations that use those secrets.

**Type:** `attribute set of (null or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "/etc/dropbear/dropbear_rsa_host_key" =
    ./secret-dropbear-key;
}
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `boot.initrd.services.bcache.enable`

Whether to enable bcache support in the initrd.

**Type:** `boolean`

**Default:**

```nix
config.boot.bcache.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/bcache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/bcache.nix)

## `boot.initrd.services.lvm.enable`

Whether to enable booting from LVM2 in the initrd.

**Type:** `boolean`

**Default:**

```nix
config.services.lvm.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/lvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/lvm.nix)

## `boot.initrd.services.resolved.enable`

Whether to enable resolved for stage 1 networking. Uses the toplevel 'services.resolved' options for 'resolved.conf'

**Type:** `unspecified value`

**Default:**

```nix
"config.boot.initrd.systemd.network.enable"
```

**Declared in:** [nixos/modules/system/boot/resolved.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/resolved.nix)

## `boot.initrd.services.udev.packages`

*This will only be used when systemd is used in stage 1.*

List of packages containing `udev` rules that will be copied to stage 1. All files found in `«pkg»/etc/udev/rules.d` and `«pkg»/lib/udev/rules.d` will be included.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `boot.initrd.services.udev.binPackages`

*This will only be used when systemd is used in stage 1.*

Packages to search for binaries that are referenced by the udev rules in stage 1. This list always contains /bin of the initrd.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `boot.initrd.services.udev.rules`

`udev` rules to include in the initrd *only*. They'll be written into file `99-local.rules`. Thus they are read and applied after the essential initrd rules.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  SUBSYSTEM=="net", ACTION=="add", DRIVERS=="?*", ATTR{address}=="00:1D:60:B9:6D:4F", KERNEL=="eth*", NAME="my_fast_network_card"
''
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `boot.initrd.supportedFilesystems`

Names of supported filesystem types, or an attribute set of file system types and their state. The set form may be used together with `lib.mkForce` to explicitly disable support for specific filesystems, e.g. to disable ZFS with an unsupported kernel.

**Type:** `(attribute set of boolean) or (list of string) convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  btrfs = true;
  zfs = lib.mkForce false;
}
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `boot.initrd.unl0kr.enable`

Whether to enable the unl0kr on-screen keyboard in initrd to unlock LUKS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/unl0kr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/unl0kr.nix)

## `boot.initrd.unl0kr.package`

The buffybox package to use.

**Type:** `package`

**Default:**

```nix
pkgs.buffybox
```

**Declared in:** [nixos/modules/system/boot/unl0kr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/unl0kr.nix)

## `boot.initrd.unl0kr.allowVendorDrivers`

Whether to load additional drivers for certain vendors (I.E: Wacom, Intel, etc.)

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/unl0kr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/unl0kr.nix)

## `boot.initrd.unl0kr.settings`

Configuration for `unl0kr`.

See `unl0kr.conf(5)` for supported values.

Alternatively, visit `https://gitlab.nura.eco/nura/buffybox/-/blob/3.2.0/unl0kr/unl0kr.conf`

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general.animations = true;
  general.backend = "drm";
  theme = {
    default = "pmos-dark";
    alternate = "pmos-light";
  };
}
```

**Declared in:** [nixos/modules/system/boot/unl0kr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/unl0kr.nix)
