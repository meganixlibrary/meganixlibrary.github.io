---
title: "GnuPG"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
---

# GnuPG

**Related articles**

- [pacman/Package signing](https://wiki.archlinux.org/title/Pacman/Package_signing)
- [Data-at-rest encryption](Data-at-rest_encryption.md)
- [List of applications/Security#Encryption, signing, steganography](List_of_applications/Security.md#encryption-signing-steganography)
- [OpenPGP](OpenPGP.md)

According to the [official website](https://www.gnupg.org/):

GnuPG is a complete and free implementation of the [OpenPGP](https://openpgp.org/about/) standard as defined by [RFC 4880](https://tools.ietf.org/html/rfc4880) (also known as PGP). GnuPG allows you to encrypt and sign your data and communications; it features a versatile key management system, along with access modules for all kinds of public key directories. GnuPG, also known as GPG, is a command line tool with features for easy integration with other applications. A wealth of frontend applications and libraries are available. GnuPG also provides support for S/MIME and Secure Shell (ssh).

> **Warning:** GnuPG started out as an implementation of the [OpenPGP](OpenPGP.md) format. However, in recent years its maintainer has actively diverged from the [OpenPGP standardization effort](OpenPGP.md#standardization) and is separately extending the format in a GnuPG specific way (see [draft-koch-librepgp](https://datatracker.ietf.org/doc/draft-koch-librepgp/)). These changes are causing compatibility issues with other implementations since version 2.4. See [#OpenPGP compatibility](GnuPG/openpgp-compatibility.md).

## Parts of this page

- [Installation](GnuPG/installation.md)
- [Configuration](GnuPG/configuration.md)
- [Usage](GnuPG/usage.md)
- [Key maintenance](GnuPG/key-maintenance.md)
- [Signatures](GnuPG/signatures.md)
- [gpg-agent](GnuPG/gpg-agent.md)
- [Smartcards](GnuPG/smartcards.md)
- [OpenPGP compatibility](GnuPG/openpgp-compatibility.md)
- [Tips and tricks](GnuPG/tips-and-tricks.md)
- [Troubleshooting](GnuPG/troubleshooting.md)
- [See also](GnuPG/see-also.md)
