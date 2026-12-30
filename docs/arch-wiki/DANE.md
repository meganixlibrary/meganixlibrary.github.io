---
title: "DANE"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/DANE"
license: "GFDL-1.3-or-later"
categories: ["Domain Name System"]
revision: 857773
updated: "2025-12-20"
---

# DANE

**Related articles**

- [DNSSEC](DNSSEC.md)

[DANE](https://en.wikipedia.org/wiki/DNS-based_Authentication_of_Named_Entities) (DNS-based Authentication of Named Entities) is a protocol to allow X.509 certificates, commonly used for [Transport Layer Security](Transport_Layer_Security.md) (TLS), to be bound to DNS names using [Domain Name System Security Extensions](https://en.wikipedia.org/wiki/Domain_Name_System_Security_Extensions) (DNSSEC) instead of (or in complement of) a pre-defined list of [Certificate Authorities](https://en.wikipedia.org/wiki/Certificate_authority) (CA).

> **Warning:** This is not a trivial article. Make sure that you know what you are doing. Read [Common mistakes](https://dane.sys4.de/common_mistakes) before going any further.

## TLSA resource record

The [TLSA](https://en.wikipedia.org/wiki/TLSA) resource record is an own type of DNS record. It consists of port number and protocol of the service secured by it. An example record for port 25 over tcp could look like `_25._tcp.example.com IN TLSA 3 0 1 $DATA`. The TLSA parameters `3 0 1` are explaining the data following it. The first number is the Certificate Usage Field, the second is the Selector Field and the third is named Matching Type Field.

**Certificate Usage Field**

| Value | Name | Description |
|---|---|---|
| 0 | PKIX trust anchor | Hash contains a public CA from the x509 tree by which your cert has to be signed |
| 1 | PKIX end entity | Hash contains your cert which also has to pass x509 validation |
| 2 | DANE trust anchor | Hash contains a private CA (unknown to the x509 tree) by which your cert has to be signed |
| 3 | DANE end entity | Hash contains your cert which is not matched against any other validation |

> **Note:** Certificate Usage 0 and 1 are not allowed for use with email servers (port 25). See [RFC 7672 3.1.3](https://tools.ietf.org/html/rfc7672#section-3.1.3) for details.

**Selector Field**

| Value | Name | Description |
|---|---|---|
| 0 | cert | DATA is based on the full cert |
| 1 | SPKI | DATA is based on public key only |

**Matching Type Field**

| Value | Name | Description |
|---|---|---|
| 0 | Full | DATA is the full cert or SPKI |
| 1 | sha256 | DATA is the sha256 hash of the cert or SPKI |
| 2 | sha512 | DATA is the sha512 hash of the cert or SPKI |

The RR can also easily be generated with [ldns-dane(1)](https://man.archlinux.org/man/ldns-dane.1) from [ldns](https://archlinux.org/packages/?name=ldns).

## SSHFP resource record

See [OpenSSH#SSHFP record](OpenSSH/server-usage.md#sshfp-record).

## DANE supporting software

- [Postfix](Postfix.md#dane-dnssec)
- [Exim](Exim.md) > 4.85
- [Prosody](Prosody.md) (via [prosody-mod-s2s-auth-dane](https://aur.archlinux.org/packages/prosody-mod-s2s-auth-dane/) (AUR))

## See also

- [DANE Validator](https://danetools.com/dane)
- [Firefox extension to check DNSSEC/DANE status of websites](https://addons.mozilla.org/firefox/addon/dnssec-dane-padlock/)
- [Common implementation mistakes](https://dane.sys4.de/common_mistakes)
- [Generate TLSA records online](https://www.huque.com/bin/gen_tlsa)
