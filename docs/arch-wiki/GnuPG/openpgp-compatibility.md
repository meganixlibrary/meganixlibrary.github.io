---
title: "GnuPG: OpenPGP compatibility"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#OpenPGP_compatibility"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: OpenPGP compatibility

GnuPG started out as an implementation of the [OpenPGP](../OpenPGP.md) format. Currently, the project is based on [RFC 4880](https://tools.ietf.org/html/rfc4880) and does not support [RFC 9580](https://tools.ietf.org/html/rfc9580) (which supersedes RFC 4880).

However, beginning with version 2.4.0 (from December 2022) GnuPG has opted to roll out changes and extensions to the format outside of the IETF process (see [draft-koch-librepgp](https://datatracker.ietf.org/doc/draft-koch-librepgp/)).

Most of the GnuPG-proprietary formats (which diverge from the [OpenPGP standard](../OpenPGP.md#standardization)) carry "version 5" or "packet type 20" (these code points are not used in the IETF OpenPGP standard) and introduce incompatibilities:

- GnuPG's "version 5" keys use different fingerprints from v4 (longer, due to the use of SHA-256), but are also visually indistinguishable from v6 (RFC 9580) fingerprints.
- GnuPG's "version 5" signatures use a different calculation method with known design flaws.
- GnuPG's "type 20" symmetrically encrypted data packet format ([OCB Encrypted Data Packet](https://www.ietf.org/archive/id/draft-koch-librepgp-01.html#name-ocb-encrypted-data-packet-t)) is added, however it also has known design flaws. Support for this format is signalled with a "feature flag" which is aggressively enabled by default. See [#Disable unsupported AEAD mechanism](openpgp-compatibility.md#disable-unsupported-aead-mechanism).
- GnuPG's [Post-Quantum Cryptography](https://www.ietf.org/archive/id/draft-koch-librepgp-01.html#name-post-quantum-cryptography) formats again diverge from the upcoming IETF specification (see [draft-ietf-openpgp-pqc](https://datatracker.ietf.org/doc/draft-ietf-openpgp-pqc/)) in arbitrary details that cause incompatibility.

External reviews have raised concerns about the soundness of the format extensions by GnuPG (see [A Summary of Known Security Issues in LibrePGP](https://blog.pgpkeys.eu/security-issues-librepgp-2024-08.html)).

See [A Critique on "A Critique on the OpenPGP Updates"](https://blog.pgpkeys.eu/critique-critique.html) for a more in-depth discussion of concerns with regard to the GnuPG-specific format changes and ["Comparison of RFC 9580 and LibrePGP"](https://github.com/crypto-security-tools/OpenPGP-LibrePGP-comparison/releases/download/v1.4/opgp-lpgp-comp.pdf) for a detailed technical comparison.

Arch Linux's position is to prefer compatibility with the [OpenPGP](../OpenPGP.md) standard. To this end the patches from the [FreePG project](https://freepg.org/) (jointly maintained by package maintainers from several Linux distributions) are applied to the [gnupg](https://archlinux.org/packages/?name=gnupg) package. This ensures the longterm compatibility with other [OpenPGP](../OpenPGP.md) implementations and avoids vendor lock-in by default.

## Disable unsupported AEAD mechanism

With [gnupg](https://archlinux.org/packages/?name=gnupg) 2.4, `gpg` generates keys, which advertise support for a GnuPG specific [AEAD](https://en.wikipedia.org/wiki/Authenticated_encryption#Authenticated_encryption_with_associated_data_.28AEAD.29) encryption mechanism (based on [OCB](https://en.wikipedia.org/wiki/OCB_mode)). However, this flavor of AEAD is not supported by other [OpenPGP](../OpenPGP.md) implementations!

Although many downstreams attempt to remove this new default by [patching the GnuPG sources](https://gitlab.archlinux.org/archlinux/packaging/packages/gnupg/-/blob/cfc8f931ee3167a3673b249018dbba527d7428f8/gnupg-2.4-revert_default_rfc4880bis.patch), when using `--full-gen-key` the OCB based custom AEAD encryption mechanism is nonetheless set for the new key.

Whether GnuPG's custom AEAD is set for a key can be inspected with the help of `gpg` itself:

`$ gpg --list-secret-keys --list-options=show-pref-verbose FINGERPRINT`
```
...
uid           [ultimate] Archie <archie@archlinux.example>
              Cipher: AES256, AES192, AES, 3DES
              AEAD: OCB
              Digest: SHA512, SHA384, SHA256, SHA224, SHA1
              Compression: ZLIB, BZIP2, ZIP, Uncompressed
              Features: MDC, AEAD, Keyserver no-modify
...
```

This mechanism can be disabled:

```
$ gpg --expert --edit-key FINGERPRINT
gpg> setpref AES256 AES192 AES SHA512 SHA384 SHA256 SHA224 ZLIB BZIP2 ZIP
Set preference list to:
    Cipher: AES256, AES192, AES, 3DES
    AEAD:
    Digest: SHA512, SHA384, SHA256, SHA224, SHA1
    Compression: ZLIB, BZIP2, ZIP, Uncompressed
    Features: MDC, Keyserver no-modify
Really update the preferences? (y/N) y
```
