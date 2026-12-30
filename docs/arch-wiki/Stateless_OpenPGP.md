---
title: "Stateless OpenPGP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Stateless_OpenPGP"
license: "GFDL-1.3-or-later"
categories: ["Encryption", "OpenPGP"]
revision: 881520
updated: "2026-07-15"
---

# Stateless OpenPGP

**Related articles**

- [Data-at-rest encryption](Data-at-rest_encryption.md)
- [List of applications/Security#Encryption, signing, steganography](List_of_applications/Security.md#encryption-signing-steganography)
- [OpenPGP](OpenPGP.md)
- [OpenPGP card](OpenPGP_card.md)

Stateless OpenPGP (SOP) is a standard for command line interface (CLI) tools to perform [OpenPGP](OpenPGP.md) operations. It is defined in a [dedicated IETF draft](https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/) outlining its features and syntax.

SOP is a lean approach to signing/verification and encryption/decryption operations on messages. [Certificates](https://openpgp.dev/book/glossary.html#term-OpenPGP-Certificate) and/or [keys](https://openpgp.dev/book/glossary.html#term-Transferable-Secret-Key) for all operations must be explicitly specified.

Usually private key operations use *software keys*. However, private key material on hardware security devices can also be used with some SOP implementations.

Many SOP implementations exist and are cross-tested in an [interoperability test suite](https://tests.sequoia-pgp.org/).

Although implementations provide executables of differing names, they all have the same CLI and the core functionality can be used interchangeably.

## Installation

Several implementations are available for [installation](Help/Reading.md#installation-of-packages):

- [gosop](https://archlinux.org/packages/?name=gosop)
- [rsop](https://archlinux.org/packages/?name=rsop)
- [rsop-oct](https://archlinux.org/packages/?name=rsop-oct)
- [sequoia-sop](https://archlinux.org/packages/?name=sequoia-sop)

## Features

While SOP offers a uniform interface, implementations are free to support different subsets of the cryptographic mechanisms that OpenPGP specifies. Different versions of the format as well as hardware backed keys may be supported.

> **Note:** None of the SOP implementations offer support for [draft-koch-librepgp](https://datatracker.ietf.org/doc/draft-koch-librepgp/).

**Stateless OpenPGP implementations**

| Package | [RFC 4880](https://tools.ietf.org/html/rfc4880) (+ [RFC 6637](https://tools.ietf.org/html/rfc6637)) | [RFC 9580](https://tools.ietf.org/html/rfc9580) | [RFC 9980](https://tools.ietf.org/html/rfc9980) | [Hardware backed keys](https://datatracker.ietf.org/doc/draft-dkg-openpgp-hardware-secrets/) |
|---|---|---|---|---|
| [gosop](https://archlinux.org/packages/?name=gosop) | Yes | Yes | No | No |
| [rsop](https://archlinux.org/packages/?name=rsop) | Yes | Yes | Yes | No |
| [rsop-oct](https://archlinux.org/packages/?name=rsop-oct) | Yes | No | No | [Yes](OpenPGP_card.md) |
| [sequoia-sop](https://archlinux.org/packages/?name=sequoia-sop) | Yes | Yes | No | No |

### Hardware device support

When using hardware security devices, SOP parameters that usually specify private key material instead only specify public key material.

This public key material serves as an explicit reference to locate and use a hardware device that provides the corresponding private key material.

## Tips and tricks

The below examples assume, that the name of the SOP executable (e.g. *gosop*, *rsop*, *rsop-oct* or *sqop*) is stored in the environment variable `$SOP`.

> **Tip:** When using [rsop-oct](https://archlinux.org/packages/?name=rsop-oct) it is possible to use private key material that resides on an [OpenPGP card](OpenPGP_card.md). Relevant private signing or decryption keys are expected to have been added to an [OpenPGP card](OpenPGP_card.md) device (e.g. using [OpenPGP-card-tools](OpenPGP-card-tools.md)) which is connected to the machine where `rsop-oct` is used.

### Create a private key

To create an OpenPGP [transferable secret key](https://openpgp.dev/book/glossary.html#term-Transferable-Secret-Key) (aka. private key) with the [User ID](https://openpgp.dev/book/glossary.html#term-User-ID) `<archie@example.org>` use:

```
$ $SOP generate-key "<archie@example.org>" > archie.tsk
```

### Extract certificate

To extract the [certificate](https://openpgp.dev/book/glossary.html#term-OpenPGP-Certificate) (aka. public key) from the created transferable secret key use:

```
$ $SOP extract-cert > archie.cert < archie.tsk
```

### Create detached signature

To create a [detached signature](https://openpgp.dev/book/glossary.html#term-Detached-Signature) for a message use:

```
$ echo "Hello world" | $SOP sign archie.tsk > msg.sig
```

> **Tip:** To create the same signature using an [OpenPGP card](OpenPGP_card.md), `rsop-oct` needs to be provided with a certificate instead of a private key:
> ```
> $ echo "Hello world" | rsop-oct sign archie.cert > msg.sig
> ```

### Verify detached signature

To verify the detached signature, provide the original message, the signature as well as the OpenPGP certificate:

`$ echo "Hello world" | $SOP verify msg.sig archie.cert`
```
2024-02-27T17:36:28Z 12b7169b5fc99d1a2d546b8755d1f4d8a355f3cb 12b7169b5fc99d1a2d546b8755d1f4d8a355f3cb mode:binary
```

### Encrypt a message

Messages can be encrypted by providing the message and the OpenPGP certificate of the recipient:

```
$ echo "Hello world" | $SOP encrypt archie.cert > encrypted.msg
```

### Decrypt a message

Recipients of encrypted messages can decrypt them by providing the encrypted message and their transferable secret key:

`$ $SOP decrypt archie.tsk < encrypted.msg`
```
Hello world
```

> **Tip:** To decrypt this message using an [OpenPGP card](OpenPGP_card.md), `rsop-oct` needs to be provided with a certificate instead of a private key:
>
> `$ rsop-oct decrypt archie.cert < encrypted.msg`
> ```
> Hello world
> ```

### Create cleartext signed message

[Cleartext signed](https://openpgp.dev/book/glossary.html#term-Cleartext-Signature) messages can be created by providing the message and the signer's transferable secret key:

`$ echo "Hello world" | $SOP inline-sign --as clearsigned archie.tsk`
```
-----BEGIN PGP SIGNED MESSAGE-----

Hello world

-----BEGIN PGP SIGNATURE-----

wnUEARYKAB0WIQQStxabX8mdGi1Ua4dV0fTYo1XzywUCZd4eOgAKCRBV0fTYo1Xz
yyqJAQDUD/lbhqOHL/O0cjtytXQXnMOx5twW3FT3RJPlu9JZUAEA2OAMhzLmX6Bb
mXz8Tu0eApqbxu64ksieL8YNN20IwQs=
=77wU
-----END PGP SIGNATURE-----
```

> **Tip:** The [OpenPGP card](OpenPGP_card.md) use with `rsop-oct` works analogous to the example outlined in [#Create detached signature](Stateless_OpenPGP.md#create-detached-signature).

## See also

- [IETF draft](https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/)
- [Interoperability test suite](https://tests.sequoia-pgp.org/)
- [OpenPGP for application developers](https://openpgp.dev/book/)
