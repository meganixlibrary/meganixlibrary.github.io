---
title: "GnuPG: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#Installation"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: Installation

[gnupg](https://archlinux.org/packages/?name=gnupg) should already be installed on your system as it is a dependency of [pacman](https://archlinux.org/packages/?name=pacman).

This will also install [pinentry](https://archlinux.org/packages/?name=pinentry), a collection of simple PIN or passphrase entry dialogs which GnuPG uses for passphrase entry. The shell script `/usr/bin/pinentry` determines which *pinentry* dialog is used, in the order described at [#pinentry](gpg-agent.md#pinentry).

If you want to use a graphical frontend or program that integrates with GnuPG, see [List of applications/Security#Encryption, signing, steganography](../List_of_applications/Security.md#encryption-signing-steganography).
