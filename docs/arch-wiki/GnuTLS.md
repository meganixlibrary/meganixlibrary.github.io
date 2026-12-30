---
title: "GnuTLS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuTLS"
license: "GFDL-1.3-or-later"
categories: ["Transport Layer Security"]
revision: 801084
updated: "2024-02-23"
---

# GnuTLS

According to [Wikipedia](https://en.wikipedia.org/wiki/GnuTLS):

**GnuTLS** (the **GNU Transport Layer Security Library**) is a free software implementation of the TLS, SSL and DTLS protocols. It offers an application programming interface (API) for applications to enable secure communication over the network transport layer, as well as interfaces to access X.509, PKCS #12 and other structures.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [gnutls](https://archlinux.org/packages/?name=gnutls) package.

For integration with the [Apache HTTP Server](Apache_HTTP_Server.md) install [mod_gnutls](Apache_HTTP_Server/mod_gnutls.md).

## Usage

See [certtool(1)](https://man.archlinux.org/man/certtool.1) for the command used in the following sections and the [info document](https://www.gnutls.org/manual/html_node/index.html) for the API documentation.

### Generate a private key

```
$ certtool --generate-privkey --outfile private_key
```

### Generate a certificate signing request

```
$ certtool --generate-request --load-privkey private_key --outfile file
```

### Generate a self-signed certificate

```
$ certtool --generate-self-signed --load-privkey private_key --outfile file
```

### Inspect a certificate

```
$ certtool --certificate-info --infile file
```

## See also

- [Official website](https://www.gnutls.org/)
