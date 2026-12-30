---
title: "OpenPGP card"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenPGP_card"
license: "GFDL-1.3-or-later"
categories: ["Authentication", "Encryption", "OpenPGP"]
revision: 832055
updated: "2025-04-14"
---

# OpenPGP card

**Related articles**

- [Data-at-rest encryption](Data-at-rest_encryption.md)
- [List of applications/Security#Encryption, signing, steganography](List_of_applications/Security.md#encryption-signing-steganography)
- [Nitrokey](Nitrokey.md)
- [OpenPGP](OpenPGP.md)
- [OpenPGP-card-tools](OpenPGP-card-tools.md)
- [Smartcards](Smartcards.md)
- [Yubikey](YubiKey.md)

[OpenPGP card](https://en.wikipedia.org/wiki/OpenPGP_card) describes an open standard for an application that runs on hardware security devices. Both open and closed source implementations exist.

The motivation to use OpenPGP card devices, as for all hardware security devices, is to not expose the private key material to the host computer.

With OpenPGP card it is possible to cover all [OpenPGP](OpenPGP.md) private key operations: Decryption and signing.

## Installation

OpenPGP card devices can either be used with [pcsclite](https://archlinux.org/packages/?name=pcsclite) and the [ccid](https://archlinux.org/packages/?name=ccid) driver or with [gnupg](https://archlinux.org/packages/?name=gnupg) which includes its own, custom [CCID](https://en.wikipedia.org/wiki/CCID_%28protocol%29) driver.

> **Note:** [GnuPG](GnuPG.md) can optionally [use the standard pcsclite smartcard middleware](GnuPG/smartcards.md#gnupg-with-pcscd-pcsc-lite) to access OpenPGP card devices.

## Key slots

OpenPGP card devices offer three dedicated slots for private key material, one each for signing, decryption and authentication.

> **Note:** Some [YubiKey](YubiKey.md) devices offer a proprietary extension of the OpenPGP card standard, that adds a fourth special-purpose key slot called [attestation](https://developers.yubico.com/PGP/Attestation.html).

## Ssh-agent

Using private key material in an authentication slot [SSH](Secure_Shell.md) logins can be performed by an [ssh-agent](SSH_keys.md#ssh-agents) implementation that can use OpenPGP card devices. Available options include [GnuPG as ssh-agent](GnuPG/gpg-agent.md#ssh-agent) and [openpgp-card-ssh-agent](SSH_keys.md#openpgp-card-ssh-agent).

## Further use-cases

OpenPGP card devices can be used in a wide range of contexts to perform [OpenPGP](OpenPGP.md) operations for signing and decryption. Typical uses include [signing commits with git](Git.md#signing-commits) and [data-at-rest encryption](Data-at-rest_encryption.md) when integrating [Thunderbird with OpenPGP cards](Thunderbird.md#use-openpgp-with-external-gnupg) or when using [pass](Pass.md) for passwords.

## See also

- ["Functional Specification of the OpenPGP application on ISO Smart Card Operating Systems" by Achim Pietig](https://gnupg.org/ftp/specs/OpenPGP-smart-card-application-3.4.1.pdf)
- [Gnuk - An OpenPGP card implementation in C targeting STM32F103 processors](https://www.fsij.org/doc-gnuk/intro.html)
- [opcard-rs - OpenPGP card implementation in Rust](https://github.com/Nitrokey/opcard-rs)
- [SmartPGP - JavaCard implementation of the OpenPGP card specification](https://github.com/github-af/SmartPGP)
- [Yubico's closed source OpenPGP card implementation](https://developers.yubico.com/PGP/)
