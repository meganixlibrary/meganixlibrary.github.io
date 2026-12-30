---
title: "Trusted Platform Module"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Trusted_Platform_Module"
license: "GFDL-1.3-or-later"
aliases: ["TPM", "Tpm"]
categories: ["Security", "Hardware"]
revision: 886970
updated: "2026-10-06"
---

# Trusted Platform Module

**Related articles**

- [Self-encrypting drives](Self-encrypting_drives.md)
- [Smartcards](Smartcards.md)
- [Trusted Platform Module/1.2](Trusted_Platform_Module/1.2.md)

> **This article or section needs expansion.** **Reason:** Needs clarification about usage difference between TPM 1.2 and 2.0, Evil Maid attack defense and Trusted boot. PCR registers sealing and using in combination with LUKS. (Discuss in [Talk:Trusted Platform Module](https://wiki.archlinux.org/title/Talk:Trusted_Platform_Module))

[Trusted Platform Module](https://en.wikipedia.org/wiki/Trusted_Platform_Module) (TPM) is an international standard for a secure cryptoprocessor, which is a dedicated microprocessor designed to secure hardware by integrating cryptographic keys into devices.

In practice a TPM can be used for various different security applications such as [secure boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md), key storage and [random number generation](Random_number_generation.md).

TPM is naturally supported only on devices that have TPM hardware support. If your hardware has TPM support but it is not showing up, it might need to be enabled in the BIOS settings.

> **Note:** There are two very different TPM specifications: 2.0 and 1.2, which also use different software stacks. **This article only describes TPM 2.0**, for the older TPM 1.2 see [/1.2](Trusted_Platform_Module/1.2.md).

## Checking TPM support

Most modern computers support TPM 2.0, as it has been [required](https://www.computerworld.com/article/3101427/microsoft-mandates-windows-10-hardware-change-for-pc-security.html) for Windows 10 certification since 2016. To check support on your system, use any of the following methods:

- check the logs, e.g., by running `journalctl -k --grep=tpm` as root
- read the value of `/sys/class/tpm/tpm0/device/description`[\[1\]](https://github.com/tpm2-software/tpm2-tools/issues/604#issuecomment-342784674), `/sys/class/tpm/tpm0/device/firmware_node/description`, or `/sys/class/tpm/tpm0/tpm_version_major`:

`$ cat /sys/class/tpm/tpm0/device/description`
```
TPM 2.0 Device
```

- use [systemd-analyze(1)](https://man.archlinux.org/man/systemd-analyze.1) to check for TPM 2.0 and the necessary software dependencies:
  ```
  $ systemd-analyze has-tpm2
  ```

TPM 2.0 allows direct access via `/dev/tpm0` (one client at a time), kernel-managed access via `/dev/tpmrm0`, or managed access through the [tpm2-abrmd](https://archlinux.org/packages/?name=tpm2-abrmd) resource manager daemon. [According to](https://groups.google.com/g/linux.debian.bugs.dist/c/OWBHw40g6Vk/m/rnwwkVapDAAJ) a systemd project member, using [tpm2-abrmd](https://archlinux.org/packages/?name=tpm2-abrmd) is no longer recommended. There are two choices of userspace tools, [tpm2-tools](https://archlinux.org/packages/?name=tpm2-tools) by Intel and [ibm-tss](https://aur.archlinux.org/packages/ibm-tss/) (AUR) by IBM.

TPM 2.0 requires [UEFI](Unified_Extensible_Firmware_Interface.md) boot; BIOS or Legacy boot systems can only use TPM 1.2.

Some TPM chips can be switched between 2.0 and 1.2 through a firmware upgrade (which can be done only a limited number of times).

## Usage

Many informative resources to learn how to configure and make use of TPM 2.0 services in daily applications are available from the [tpm2-software community](https://tpm2-software.github.io/).

### LUKS encryption

It is possible to encrypt volumes using keys securely stored in the TPM. This approach ensures that your drives remain locked unless the TPM is present and specific conditions are met, such as the integrity of the firmware or [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) state (see [#Accessing PCR registers](Trusted_Platform_Module.md#accessing-pcr-registers)).

This mechanism can be used to automatically decrypt the root volume during the boot process, similarly to how BitLocker works on Windows or FileVault on macOS. While this provides strong protection if the drive is removed from the computer with the TPM, data protection will only rely on basic measures like user passwords and system settings if the entire PC is stolen. To mitigate this, you can:

- Consider encrypting user data, such as individual home folders, with a different mechanism, such as [fscrypt](Fscrypt.md#encrypt-a-home-directory) or [systemd-homed](Systemd-homed.md#luks-home-directory).
- Use a **TPM pin** to benefit from the security properties of the TPM, while avoiding completely unattended unlocking. A TPM usually has a default policy for its properties. For example
  ```
  # tpm2_getcap properties-variable | grep MAX_AUTH_FAIL
  ```

  returns the maximum number of pin authentication tries. Inform yourself about the TPM configuration, configuring adequate properties can help to keep the pin short, see [tpm2_dictionarylockout(1)](https://man.archlinux.org/man/tpm2_dictionarylockout.1) for information.

> **Warning:** Be aware that this method makes you more vulnerable to [cold boot attacks](https://en.wikipedia.org/wiki/Cold_boot_attack).

[systemd-cryptenroll](Systemd-cryptenroll.md) and [Clevis](Clevis.md) allow locking LUKS volumes with a key stored in the TPM. Additionally, systemd-cryptenroll enables tying the encryption to signed policies instead of static PCR values (See [systemd-cryptenroll(1)](https://man.archlinux.org/man/systemd-cryptenroll.1)).

### SSH

For TPM sealed SSH keys, there are two options:

- **ssh-tpm-agent** — ssh-agent compatible agent using TPM backed keys.
  <https://github.com/Foxboron/ssh-tpm-agent> || [ssh-tpm-agent](https://archlinux.org/packages/?name=ssh-tpm-agent)

  See [Store ssh keys inside the TPM: ssh-tpm-agent](https://linderud.dev/blog/store-ssh-keys-inside-the-tpm-ssh-tpm-agent/).

- **tpm2-pkcs11** — PKCS#11 interface for Trusted Platform Module 2.0 hardware.
  <https://github.com/tpm2-software/tpm2-pkcs11> || [tpm2-pkcs11](https://archlinux.org/packages/?name=tpm2-pkcs11)

  See [SSH configuration](https://github.com/tpm2-software/tpm2-pkcs11/blob/master/docs/SSH.md) and [Using a TPM for SSH authentication](https://incenp.org/notes/2020/tpm-based-ssh-key.html) (2020-01).

### systemd-creds

[systemd-creds](Systemd-creds.md) uses TPM to securely store and retrieve credentials used by systemd units.

### GnuPG

> **This article or section needs expansion.** **Reason:** Add instructions for probing the TPM to find out which keys it supports. (Discuss in [Talk:Trusted Platform Module](https://wiki.archlinux.org/title/Talk:Trusted_Platform_Module))

[GnuPG](GnuPG.md), since version 2.3, supports moving compatible keys into the TPM. See [Using a TPM with GnuPG 2.3](https://gnupg.org/blog/20210315-using-tpm-with-gnupg-2.3.html) for the instructions.

### OpenSSL

There are [OpenSSL providers](OpenSSL.md#use-third-party-providers) and OpenSSL engines that implement storing keys in the TPM.

- **tpm2-openssl** — OpenSSL Provider for TPM2 integration.
  <https://github.com/tpm2-software/tpm2-openssl> || [tpm2-openssl](https://archlinux.org/packages/?name=tpm2-openssl)

- **tpm2-tss-engine** — OpenSSL Engine for TPM2 devices.
  <https://github.com/tpm2-software/tpm2-tss-engine> || [tpm2-tss-engine](https://archlinux.org/packages/?name=tpm2-tss-engine)

  See [Using the TPM - It's Not Rocket Science (Anymore)](https://www.youtube.com/watch?v=XwaSyHJIos8) - Johannes Holland & Peter Huewe (2020-11, Youtube)

### Other good examples of TPM 2.0 usage

- [Configuring Secure Boot + TPM 2](https://www.tevora.com/threat-blog/configuring-secure-boot-tpm-2/) (2018-06, Debian)

## Accessing PCR registers

> **This article or section needs expansion.** **Reason:** It's probably wiser to list only useful PCRs and give real life examples of when to use them, rather than listing all existing PCRs. (Discuss in [Talk:Trusted Platform Module#PCR register table](https://wiki.archlinux.org/title/Talk:Trusted_Platform_Module#PCR_register_table))

Platform Configuration Registers (PCR) allow binding of the encryption of secrets to specific software versions and system state via hashes, so that the enrolled key is only accessible (may be "unsealed") if specific trusted software and/or configuration is used.

PCRs are intended to be used for platform hardware and software integrity verification between boots (e.g. protection against [Evil Maid attack](https://en.wikipedia.org/wiki/en:Evil_Maid_attack)).

The [TCG PC Client Specific Platform Firmware Profile Specification](https://trustedcomputinggroup.org/resource/pc-client-specific-platform-firmware-profile-specification/) defines the registers in use, and [The Linux TPM PCR Registry](https://uapi-group.org/specifications/specs/linux_tpm_pcr_registry/) assigns Linux system components using them.

The registers are:

| PCR | Description | Extended by |
|---|---|---|
| PCR0 | Core System Firmware executable code (aka Firmware). May change if you upgrade your UEFI. | Firmware |
| PCR1 | Core System Firmware data (aka UEFI settings; configured boot order, for example) | Firmware |
| PCR2 | Extended or pluggable executable code (aka [OpROMs](https://en.wikipedia.org/wiki/Option_ROM)) | Firmware |
| PCR3 | Extended or pluggable firmware data. Set during Boot Device Select UEFI boot phase. | Firmware |
| PCR4 | Boot Manager Code and Boot Attempts. Measures the boot manager and the devices that the firmware tried to boot from. | Firmware |
| PCR5 | Boot Manager Configuration and Data. Can measure configuration of boot loaders; includes the GPT Partition Table. | Firmware |
| PCR6 | Resume from S4 and S5 Power State Events | Firmware |
| PCR7 | Secure Boot State. Contains the full contents of PK/KEK/db, as well as the specific certificates used to validate each boot application[\[2\]](https://superuser.com/questions/1640985/how-to-enable-bitlocker-when-booting-windows-10-from-a-non-microsoft-boot-manage) | Firmware, shim (adds MokList, MokListX, and MokSBState) |
| PCR8¹ | Hash of the kernel command line | [GRUB](https://lists.gnu.org/archive/html/grub-devel/2017-07/msg00003.html) |
| PCR9¹ | Hash of the initramfs and EFI Load Options | Linux (measures the initramfs and EFI Load Options, essentially the kernel cmdline options) |
| PCR10¹ | Reserved for Future Use |  |
| PCR11¹ | Hash of the [Unified kernel image](Unified_kernel_image.md) | [systemd-stub(7)](https://man.archlinux.org/man/systemd-stub.7) |
| PCR12¹ | Overridden kernel command line, Credentials | [systemd-stub(7)](https://man.archlinux.org/man/systemd-stub.7) |
| PCR13¹ | System Extensions | [systemd-stub(7)](https://man.archlinux.org/man/systemd-stub.7) |
| PCR14¹ | shim's MokList, MokListX, and MokSBState.[\[3\]](https://github.com/rhboot/shim/blob/main/README.tpm) | shim |
| PCR15¹ | Hash of the LUKS volume key | [systemd-cryptsetup](https://systemd.io/TPM2_PCR_MEASUREMENTS/#pcr-measurements-made-by-systemd-cryptsetup-userspace) |
| PCR16¹ | Debug. May be used and reset at any time. May be absent from an official firmware release. |  |
| PCR23 | Application Support. The OS can set and reset this PCR. |  |

1. Use case defined by the OS and might change between various Linux distros and Windows devices.

On Windows, BitLocker uses PCR8-11 (Legacy) or PCR11-14 (UEFI) for its own purposes. Documentation from tianocore[\[4\]](https://github.com/tianocore-docs/edk2-TrustedBootChain/blob/main/4_Other_Trusted_Boot_Chains.md).

[tpm2-totp](https://archlinux.org/packages/?name=tpm2-totp) facilitates this check with a human observer and dedicated trusted device.

The current PCR values can be listed with [systemd-analyze(1)](https://man.archlinux.org/man/systemd-analyze.1):

```
$ systemd-analyze pcrs
```

Or, alternatively with [tpm2_pcrread(1)](https://man.archlinux.org/man/tpm2_pcrread.1) from [tpm2-tools](https://archlinux.org/packages/?name=tpm2-tools):

```
# tpm2_pcrread
```

## PCR policies

With TPM2 it is possible to bind secrets, like the LUKS root decryption key, to a signed policy rather than raw PCR values. These policies add flexibility by allowing PCR values to vary, provided there is a valid PCR signature for these values which matches the public key enrolled with the secret. For instance, rather than simply tying the encryption key to the PCR7 value (which only checks that Secure Boot has not been disabled or tampered with) you can bind it to a PCR policy that verifies the booting of a known [Unified kernel image](Unified_kernel_image.md) (UKI), with all its components measured during the boot process. See [systemd-cryptenroll(1) § TPM2 PCRs and policies](https://man.archlinux.org/man/systemd-cryptenroll.1#TPM2_PCRs_and_policies).

The example below enables decrypting a root partition during boot, (i.e. in the [initramfs](Arch_boot_process.md#initramfs) stage), without the encryption key being accessible after the system has fully booted up. See [ukify(1)](https://man.archlinux.org/man/ukify.1) for examples with multiple trust policies for different phases of the boot.

First generate the necessary signing keys:

```
# ukify genkey \
        --pcr-private-key=/etc/systemd/tpm2-pcr-private-key-initrd.pem \
        --pcr-public-key=/etc/systemd/tpm2-pcr-public-key-initrd.pem
```

> **Note:** The default path is `/etc/systemd/tpm2-pcr-public-key.pem` and the file is automatically picked up by systemd-cryptenroll if it exists. This default needs to be used to sign all phases for things like `systemd-tpm2-setup.service` that operate in the host OS. The `/etc/systemd/tpm2-pcr-public-key-initrd.pem` key in this example will be used to seal the LUKS volume to only the `enter-initrd` phase.

Create `/etc/kernel/uki.conf` or copy the template from `/usr/lib/kernel/uki.conf`. Although PCR policies can be used without Secure Boot, it makes sense to also sign your UKI, so update the following as needed with your keys:

`/etc/kernel/uki.conf`
```
[UKI]
SecureBootSigningTool=systemd-sbsign
SignKernel=false
SecureBootPrivateKey=/etc/kernel/secure-boot-private-key.pem
SecureBootCertificate=/etc/kernel/secure-boot-certificate.pem
PCRPKey=/etc/systemd/tpm2-pcr-public-key-initrd.pem
Splash=/usr/share/systemd/bootctl/splash-arch.bmp
SignInitrdPCRs=yes

[PCRSignature:initrd]
Phases=enter-initrd
PCRPrivateKey=/etc/systemd/tpm2-pcr-private-key-initrd.pem
PCRPublicKey=/etc/systemd/tpm2-pcr-public-key-initrd.pem
```

> **Note:**
> - If you are using [sbctl](Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#assisted-process-with-sbctl), do not specify `SecureBootSigningTool`, `SecureBootPrivateKey` and `SecureBootCertificate` in the `[UKI]` section.
> - The `PCRPKey` option in the `[UKI]` section is optional. It defaults to the `PCRPublicKey` when only one is specified, but must be explicitly set when more than one `PCRPublicKey` is specified.

To generate the UKI, use a tool which reads `/etc/kernel/uki.conf` by default, such as [kernel-install](Kernel-install.md) or [mkinitcpio with ukify](Mkinitcpio.md#unified-kernel-images).

Finally, enroll the TPM2 policy in your LUKS volumes.

```
# systemd-cryptenroll --wipe-slot=tpm2 --tpm2-device=auto --tpm2-public-key-policyref=initrd \
                      --tpm2-public-key=/etc/systemd/tpm2-pcr-public-key-initrd.pem \
                      /dev/disk/by-designator/root-luks
```

Check the UKI with `ukify inspect /path/to/uki` to make sure it contains the `.pcrsig` section.

Also check that the LUKs volume registered the public key and policy reference:

`# cryptsetup luksDump /dev/disk/by-designator/root-luks |& grep pubkey`
```
        tpm2-pubkey:
        tpm2-pubkey-ref:  initrd
        tpm2-pubkey-pcrs: 11
```

> **Note:** Booting this UKI requires the mkinitcpio *systemd* hook.

## Tips and tricks

### Pinning a LUKS volume

Relying solely on pre-boot PCRs (PCRs 0–7) could leave the system vulnerable to rogue operating systems. To mitigate this risk, you can pin the [unified kernel image](Unified_kernel_image.md) to a specific LUKS volume, as described in [dm-crypt/System configuration#Pinning a LUKS volume](Dm-crypt/System_configuration.md#pinning-a-luks-volume).

### Using TPM as a FIDO device

See [WebAuthn#Using TPM as a FIDO device](WebAuthn.md#using-tpm-as-a-fido-device).

### Verify TPM hardware with trusted vendor Endorsement Key chain

[tpm-trust-git](https://aur.archlinux.org/packages/tpm-trust-git/) (AUR) can be used to verify your TPM's root certificate bundles. Validating the Endorsement Key Certificate's chain allows you to verify that a TPM is genuine by confirming it was manufactured by a trusted vendor.

Once the device's nature has been verified (and typically added to an inventory), you can leverage advanced security capabilities such as:

- Provisioning: securely add secrets or keys to the TPM
- Remote Attestation: verify the integrity and configuration of a remote system
- HMAC Salted Sessions: establish secure, authenticated communication channels with the TPM

Without a trusted root certificate bundle, there is no reliable way to validate the provenance of a TPM device.

## Troubleshooting

### TPM2 LUKS2 unlocking still asking for password

If you followed the [instruction described above](Trusted_Platform_Module.md#luks-encryption) for automatically unlocking luks2 devices with enrolled keys in a TPM2 hardware module, but still receive a prompt to input a password during the initramfs boot stage, then you may need to [early load](Kernel_module.md#early-module-loading) the kernel module (you can obtain its name with `systemd-cryptenroll --tpm2-device=list`) that is responsible for handling your specific TPM2 module.

### A TPM error (714) occurred attempting to create NULL primary

Starting from Linux Kernel 6.10 `CONFIG_TCG_TPM2_HMAC` was enabled by default and now TPM must support AES-128-CFB for session encryption. TPMs that do not support this mode, such as older Intel PTT, will fail to initialize the driver, resulting in `A TPM error (714) occurred attempting to create NULL primary`.

If you have a discrete/external TPM, this may happen because the TPM firmware is outdated and updates are required to support more modern algorithms. Due to the influx of cheap modules caused by Windows 11 requirement of a TPM2.0-capable module, many such boards have compatible (but backstocked) chips that are running older firmware.

> **Warning:** Updating your firmware **may** clear the configuration.
>
> Some BIOS updates also **do** reset the TPM. Plan before updating.

If there are no updates available, replacing hardware is the only complete solution. [systemd-cryptenroll](Systemd-cryptenroll.md) also requires AES-128-CFB support, so disabling kernel option is not enough and it will fails producing this error: `TPM device not usable as it does not support the required functionality (AES-128-CFB missing?).`

### libvirtd failing to start after changing tpm2-pcr key

If the `/etc/systemd/tpm2-pcr-public-key.pem` is changed to a new pair of keys, the libvirtd.service may fail to start. In this case it may be necessary to remove `/var/lib/libvirt/secrets/secrets-encryption-key` and restart the service.

### systemd-tpm2-setup failing to start after TPM reset

If the TPM was reset, and if `systemd-tpm2-setup.service` and `systemd-tpm2-setup-early.service` are failing to start, it may be necessary to remove `/var/lib/systemd/nvpcr/nvpcr-anchor.cred`.

### PCRs change after upgrading to mkinitcpio 42

After upgrading [mkinitcpio](https://archlinux.org/packages/?name=mkinitcpio) to version 42, you may be prompted to enter a password (or recovery key) and see the following errors in `journalctl` logs:

```
TPM policy does not match current system state. Either system has been tampered with or policy out-of-date: Operation not permitted
No valid TPM2 token data found.
No TPM2 metadata matching the current system state found in LUKS2 header, falling back to traditional unlocking.
```

This is because the initramfs now includes [systemd-pcrosseparator.service(8)](https://man.archlinux.org/man/systemd-pcrosseparator.service.8). See [archlinux/mkinitcpio/mkinitcpio#310](https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio/-/issues/310) for details.

You must **re-enroll** the TPM by running `systemd-cryptenroll`, as described in [#PCR policies](Trusted_Platform_Module.md#pcr-policies).

## See also

- [Gentoo:Trusted Platform Module](https://wiki.gentoo.org/wiki/Trusted_Platform_Module)
- TPM-JS testing tool: [source](https://github.com/google/tpm-js) - [live web version](https://google.github.io/tpm-js/).
