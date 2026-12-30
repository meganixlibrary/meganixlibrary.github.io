---
title: "OpenPGP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenPGP"
license: "GFDL-1.3-or-later"
categories: ["Authentication", "Encryption", "OpenPGP"]
revision: 886892
updated: "2026-10-05"
---

# OpenPGP

**Related articles**

- [OpenPGP card](OpenPGP_card.md)
- [OpenPGP-card-tools](OpenPGP-card-tools.md)
- [GnuPG](GnuPG.md)
- [Sequoia PGP](Sequoia_PGP.md)
- [Smartcards](Smartcards.md)
- [Stateless OpenPGP](Stateless_OpenPGP.md)

[OpenPGP](https://en.wikipedia.org/wiki/OpenPGP) is an open standard for cryptographic operations. It is a system based on well-understood cryptographic building blocks. OpenPGP supports the secure delivery of files and messages between a sender and a recipient. It also addresses identities and their verification.

## Software

### Applications

A number of [e-mail clients implement OpenPGP features](https://www.openpgp.org/software/), such as [Thunderbird](Thunderbird.md).

General-purpose OpenPGP commandline tools include [gnupg](https://archlinux.org/packages/?name=gnupg) and [sequoia-sq](https://archlinux.org/packages/?name=sequoia-sq).

### Stateless OpenPGP (SOP)

[Stateless OpenPGP](Stateless_OpenPGP.md) defines a generic stateless command-line interface for dealing with OpenPGP messages, known as SOP. It aims for a minimal, well-structured API covering OpenPGP object security.

For many use-cases SOP offers all required functionality and can be used as a vendor-agnostic, stand-alone alternative to tools such as [GnuPG](GnuPG.md) (see the dedicated [IETF draft](https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/) for details).

Many SOP implementations exist and are cross-tested in an [interoperability test suite](https://tests.sequoia-pgp.org/).

### Libraries

A number of [libraries](https://www.openpgp.org/software/developer/) exist for various programming languages.

## Hardware security device support

OpenPGP private keys can be securely handled on specialized hardware devices. The OpenPGP card standard defines a smart card application for this purpose. This standard is implemented on many devices, including most models of [Nitrokey](Nitrokey.md) and [YubiKey](YubiKey.md).

Users can use these [smartcards](Smartcards.md) with software such as [GnuPG](GnuPG/smartcards.md) or [OpenPGP-card-tools](OpenPGP-card-tools.md).

## Standardization

The standardization of OpenPGP takes place in the context of the [IETF OpenPGP working group](https://datatracker.ietf.org/wg/openpgp/about/).

The most recent and widely supported [IETF](https://en.wikipedia.org/wiki/Internet_Engineering_Task_Force) ratified standard for OpenPGP is [RFC 9580](https://tools.ietf.org/html/rfc9580). This standard defines formats of what is colloquially referred to as "OpenPGP version 4", as well as the new "OpenPGP version 6" format. RFC 9580 specifies the use of modern cryptographic mechanisms following best practices, including [AEAD](https://en.wikipedia.org/wiki/Authenticated_encryption#Authenticated_encryption_with_associated_data_.28AEAD.29).

[Post-quantum cryptography (PQC)](https://en.wikipedia.org/wiki/post-quantum_cryptography) for OpenPGP has been standardized as [RFC 9980](https://tools.ietf.org/html/rfc9980). It is supported in released versions of some implementations already. Most other OpenPGP implementations are planning stable releases with support soon.

Future work will center around topics such as [forward secrecy](https://en.wikipedia.org/wiki/forward_secrecy) (see [Charter 04 of the IETF OpenPGP working group](https://datatracker.ietf.org/doc/charter-ietf-openpgp/04/) for details).

## PGP Public Key Infrastructure

The OpenPGP ecosystem has developed several mechanisms to deal with [public keys](https://openpgp.dev/book/glossary.html#term-OpenPGP-Certificate). This public key infrastructure (aka PGPKI) deals with two separate concerns:

- the distribution and retrieval of certificates for communication peers
- the authentication of identities in certificates

To communicate with a peer, a copy of the peer's certificate is needed. Obtaining a copy can be achieved with one of the distribution models described in the following sections (see [#Keyserver](OpenPGP.md#keyserver) and [#Web Key Directory](OpenPGP.md#web-key-directory)).

An OpenPGP certificate contains [identity claims](https://openpgp.dev/book/glossary.html#term-Identity-Claim). Since OpenPGP is a decentralized system with no central authorities, identity claims are issued by the [certificate holder](https://openpgp.dev/book/glossary.html#term-Certificate-Holder) and can be independently verified. Depending on the [threat model](https://en.wikipedia.org/wiki/Threat_model), different methods of identity verification (aka authentication) are appropriate.

For some low-risk purposes it may be acceptable to ignore authentication and rely on [trust on first use (TOFU)](https://en.wikipedia.org/wiki/Trust_on_first_use).

A slightly higher level of assurance of authenticity is achieved by relying on validating [keyservers](OpenPGP.md#keyserver) or [Web Key Directory](OpenPGP.md#web-key-directory).

One of the highest levels of authenticity assurance can be achieved by [explicit authentication](OpenPGP.md#explicit-authentication), for example by manually verifying the [OpenPGP fingerprint](https://openpgp.dev/book/glossary.html#term-OpenPGP-Fingerprint) of a certificate.

### Keyserver

[Key server](https://en.wikipedia.org/wiki/Key_server_%28cryptographic%29) implementations of the [OpenPGP HTTP Keyserver Protocol](https://datatracker.ietf.org/doc/draft-gallagher-openpgp-hkp/) offer varying feature sets while providing users access to OpenPGP certificates.

Some keyserver instances *synchronize* OpenPGP certificates amongst each other, forming a pool of hosts that serve the same key material.

Most keyservers accept OpenPGP certificates without authentication or *validation*. However, some newer implementations enforce the validation of [User IDs](https://openpgp.dev/book/glossary.html#term-User-ID) by sending a verification e-mail to addresses connected to an uploaded certificate.

All keyservers in the below table are [GDPR](https://en.wikipedia.org/wiki/GDPR) compliant, as they provide a necessary public service for the ecosystem, allow the removal of [personal data](https://en.wikipedia.org/wiki/Personal_data) and/ or enforce opt-in of its publication.

[Third-party identity certifications](https://openpgp.dev/book/glossary.html#term-Third-party-Identity-Certification) are not distributed by all keyservers.

**OpenPGP keyservers**

| Host | Synchronizing | Validating | Identity certifications | Software |
|---|---|---|---|---|
| <https://keys.openpgp.org> | No | Yes | No | [Hagrid](https://gitlab.com/keys.openpgp.org/hagrid/) |
| <https://pgpkeys.eu/> | [Yes](https://spider.pgpkeys.eu/sks-peers) | No | Yes | [Hockeypuck](https://github.com/hockeypuck/hockeypuck) |
| <https://keyserver.ubuntu.com/> | No | No | Yes | [Hockeypuck](https://github.com/hockeypuck/hockeypuck) |
| <https://keys.mailvelope.com/> | No | Yes | No | [Mailvelope Keyserver](https://github.com/mailvelope/keyserver) |

### Web Key Directory

[Web Key Directory (WKD)](https://datatracker.ietf.org/doc/draft-koch-openpgp-webkey-service/) is a mechanism to distribute OpenPGP certificates for a given domain based on [well-known URIs](https://en.wikipedia.org/wiki/Well-known_URI).

With WKD a [web server](List_of_applications/Internet/web-servers.md) provides access to a well-known directory structure with normalized file names which allows lookup by e-mail address.

According to [GnuPG](GnuPG.md)'s wiki this mechanism is supported by [several mail hosting providers](https://wiki.gnupg.org/WKD#Mail_Service_Providers_offering_WKD).

A WKD directory structure can be created from an OpenPGP public keyring and exposed by a [web server](List_of_applications/Internet/web-servers.md). The setup can be checked for correctness using <https://wkd.dp42.dev/>.

### Explicit Authentication

Explicit authentication may mean manually verifying the OpenPGP fingerprints of a certificate with its owner over a secure channel (e.g. in person).

A variation on explicit authentication is the [Web of Trust](https://en.wikipedia.org/wiki/Web_of_trust), which encodes manual authentication as machine readable artifacts: [OpenPGP certifications](https://openpgp.dev/book/glossary.html#term-Certification) (aka signatures). Both direct certifications as well as indirect paths using [delegation](https://openpgp.dev/book/glossary.html#term-Delegation) via [trusted introducers](https://openpgp.dev/book/glossary.html#term-Trusted-introducer) can be modeled.

On Arch Linux a set of [main signing keys](https://archlinux.org/master-keys/) acts as [trust anchor](https://openpgp.dev/book/glossary.html#term-Trust-Anchor) for the project. These keys are used to certify the OpenPGP certificates of all [package maintainers](https://archlinux.org/people/package-maintainers/) and [developers](https://archlinux.org/people/developers/). Anyone is able to verify the authenticity of each packager by relying on the main signing keys as trust anchors. For Arch Linux users this can be achieved by [installing](Help/Reading.md#installation-of-packages) [archlinux-keyring](https://archlinux.org/packages/?name=archlinux-keyring) and using [pacman-key(8)](https://man.archlinux.org/man/pacman-key.8).

Alternatively, the OpenPGP fingerprints of the main signing keys can be manually configured as trust anchors by any OpenPGP user, e.g. after verifying them on <https://archlinux.org/master-keys/>. All relevant certificates can be obtained either through Arch Linux's own [web key directory](OpenPGP.md#web-key-directory), releases of the [archlinux-keyring project](https://gitlab.archlinux.org/archlinux/archlinux-keyring/) or from [keyservers](OpenPGP.md#keyserver).

## Usage examples

> **This article or section needs expansion.** **Reason:** Add subsections about encryption, decryption, signing, verification and authentication (identity, WoT and SSH) using several implementations of OpenPGP (by linking to subsections in other articles, such as [GnuPG](GnuPG.md) and [OpenPGP-card-tools](OpenPGP-card-tools.md)). (Discuss in [Talk:OpenPGP](https://wiki.archlinux.org/title/Talk:OpenPGP))

## See also

- [Website on OpenPGP](https://www.openpgp.org/)
- ["OpenPGP for application developers" by the Notes on OpenPGP project](https://openpgp.dev/book/)
- ["Functional Specification of the OpenPGP application on ISO Smart Card Operating Systems" by Achim Pietig](https://gnupg.org/ftp/specs/OpenPGP-smart-card-application-3.4.1.pdf)
- [OpenPGP interoperability test suite](https://tests.sequoia-pgp.org/)
- [Blog article on "The State of the Keyservers in 2024"](https://blog.pgpkeys.eu/state-keyservers-2024.html)
