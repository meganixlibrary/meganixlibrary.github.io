---
title: "GnuPG: Signatures"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#Signatures"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: Signatures

Signatures certify and timestamp documents. If the document is modified, verification of the signature will fail. Unlike encryption which uses the recipient public key to encrypt a document, signatures are created with the sender's private key. The recipient of a signed document then verifies the signature using the sender's public key.

## Create a signature

### Sign a file

To sign a file use the `-s`/`--sign` flag:

```
$ gpg --output doc.sig --sign doc
```

`doc.sig` contains both the compressed content of the original file `doc` and the signature in a binary format, but the file is not encrypted. However, you can combine signing with [encrypting](usage.md#encrypt-and-decrypt).

### Clearsign a file or message

To sign a file without compressing it into binary format use:

```
$ gpg --output doc.sig --clearsign doc
```

Here both the content of the original file `doc` and the signature are stored in human-readable form in `doc.sig`.

### Make a detached signature

To create a separate signature file to be distributed separately from the document or file itself, use the `--detach-sig` flag:

```
$ gpg --output doc.sig --detach-sig doc
```

Here the signature is stored in `doc.sig`, but the contents of `doc` are not stored in it. This method is often used in distributing software projects to allow users to verify that the program has not been modified by a third party.

## Verify a signature

To verify a signature use the `--verify` flag:

```
$ gpg --verify doc.sig
```

where `doc.sig` is the signed file containing the signature you wish to verify.

If you are verifying a detached signature, both the signed data file and the signature file must be present when verifying. For example, to verify Arch Linux's latest iso you would do:

```
$ gpg --verify archlinux-version.iso.sig
```

where `archlinux-version.iso` must be located in the same directory.

You can also specify the signed data file with a second argument:

```
$ gpg --verify archlinux-version.iso.sig /path/to/archlinux-version.iso
```

If a file has been encrypted in addition to being signed, simply [decrypt](usage.md#encrypt-and-decrypt) the file and its signature will also be verified.
