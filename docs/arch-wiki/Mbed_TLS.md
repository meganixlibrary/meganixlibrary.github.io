---
title: "mbed TLS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mbed_TLS"
license: "GFDL-1.3-or-later"
categories: ["Transport Layer Security"]
revision: 673199
updated: "2021-05-24"
---

# mbed TLS

According to [Wikipedia](https://en.wikipedia.org/wiki/mbed_TLS):

**mbed TLS** (previously **PolarSSL**) is an implementation of the TLS and SSL protocols and the respective cryptographic algorithms and support code required. It is dual-licensed with the Apache License version 2.0 (with GPLv2 also available). Stated on the website is that mbed TLS aims to be "easy to understand, use, integrate and expand".

## Installation

[Install](Help/Reading.md#installation-of-packages) the [mbedtls](https://archlinux.org/packages/?name=mbedtls) package.

## Usage

The command names start with "mbedtls\_", for usage examples see the [Knowledge Base](https://tls.mbed.org/kb).

### Generate an RSA private key

```
$ mbedtls_gen_key rsa_keysize=keysize filename=filename
```

### Generate a certificate signing request

```
$ mbedtls_cert_req filename=private_key subject_name=subject output_file=filename
```

[Relevant how-to](https://tls.mbed.org/kb/how-to/generate-a-certificate-request-csr)

### Generate a self-signed certificate

```
$ mbedtls_cert_write selfsign=1 issuer_key=private_key issuer_name=subject not_before=YYYYMMDDHHMMSS not_after=YYYYMMDDHHMMSS is_ca=1 max_pathlen=0 output_file=file
```

[Relevant how-to](https://tls.mbed.org/kb/how-to/generate-a-self-signed-certificate)

## See also

- [Official website](https://tls.mbed.org/)
- [API documentation](https://tls.mbed.org/api/)
