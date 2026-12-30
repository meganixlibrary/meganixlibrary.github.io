---
title: "Transport Layer Security"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Transport_Layer_Security"
license: "GFDL-1.3-or-later"
aliases: ["SSL", "TLS"]
categories: ["Transport Layer Security"]
revision: 886180
updated: "2026-09-24"
---

# Transport Layer Security

According to [Wikipedia](https://en.wikipedia.org/wiki/Transport_Layer_Security):

**Transport Layer Security** (**TLS**), and its now-deprecated predecessor, [Secure Sockets Layer](https://tools.ietf.org/html/rfc7568) (**SSL**), are cryptographic protocols designed to provide communications security over a computer network. Several versions of the protocols find widespread use in applications such as web browsing, email, instant messaging, and voice over IP (VoIP). Websites can use TLS to secure all communications between their servers and web browsers.

## Implementations

> **This article or section needs expansion.** **Reason:** Mention that NSS in contrast to the other implementations uses databases. (Discuss in [Talk:Transport Layer Security](https://wiki.archlinux.org/title/Talk:Transport_Layer_Security))

There are multiple TLS implementations available. OpenSSL should already be installed on your system as it is an indirect dependency of the [base](https://archlinux.org/packages/?name=base) [meta package](https://wiki.archlinux.org/title/Meta_package_and_package_group#Difference_between_meta_package_and_package_group) ([base](https://archlinux.org/packages/?name=base) > [coreutils](https://archlinux.org/packages/?name=coreutils) > [openssl](https://archlinux.org/packages/?name=openssl)). GnuTLS might already be installed on your system as it is required by many packages.

- **[OpenSSL](OpenSSL.md)** — A robust, commercial-grade, and full-featured toolkit for the TLS and SSL protocols; also a general-purpose cryptography library.
  <https://www.openssl.org/> || [openssl](https://archlinux.org/packages/?name=openssl)

- **[GnuTLS](GnuTLS.md)** — A free software implementation of the TLS, SSL and DTLS protocols. Offers APIs for X.509, PKCS #12 and other structures.
  <https://www.gnutls.org/> || [gnutls](https://archlinux.org/packages/?name=gnutls)

- **[Network Security Services](Network_Security_Services.md) (NSS)** — Implementation of cryptographic libraries supporting TLS/SSL and [S/MIME](https://en.wikipedia.org/wiki/S/MIME). Also supports TLS acceleration and smart cards.
  <https://developer.mozilla.org/en-US/docs/Mozilla/Projects/NSS> || [nss](https://archlinux.org/packages/?name=nss)

- **[mbed TLS](Mbed_TLS.md)** — Portable SSL/TLS implementation, aka PolarSSL.
  <https://tls.mbed.org/> || [mbedtls](https://archlinux.org/packages/?name=mbedtls)

- **[LibreSSL](https://en.wikipedia.org/wiki/LibreSSL)** — A version of the TLS/crypto stack forked from OpenSSL in 2014 by the OpenBSD project, with goals of modernizing the codebase and improving security.
  <https://www.libressl.org/> || [libressl](https://archlinux.org/packages/?name=libressl)

## Certificate authorities

With TLS, one of a set of [certificate authorities](https://en.wikipedia.org/wiki/Certificate_authority) (CAs) checks and signs for the authenticity of a [public key certificate](https://en.wikipedia.org/wiki/public_key_certificate) from a server. A client connecting to the server via TLS may verify the certificate's authenticity by relying on a digital signature from a CA. To check the digital signature, a client must have the public key of the CA, obtained via a separate path and stored as a self-signed certificate. On Arch Linux, the default set of CA certificates is provided by the [ca-certificates](https://archlinux.org/packages/?name=ca-certificates) package.

> **Note:** Arch Linux uses CA certificates from the [Mozilla CA Certificate Store](https://wiki.mozilla.org/CA) as a default set.

Arch Linux provides a centralized, system-wide interface for managing CA certificates. This interface is the library `/usr/lib/pkcs11/p11-kit-trust.so` from the [libp11-kit](https://archlinux.org/packages/?name=libp11-kit) package, which provides a [PKCS #11](https://en.wikipedia.org/wiki/PKCS_11) API for certificates stored in `/usr/share/ca-certificates/trust-source/` (the "Default Trust" token) and `/etc/ca-certificates/trust-source/` (the "System Trust" token).

For using the interface from a command line, the [p11-kit](https://archlinux.org/packages/?name=p11-kit) package provides the [trust(1)](https://man.archlinux.org/man/trust.1) utility.

For libraries that have not been ported to [PKCS #11](https://en.wikipedia.org/wiki/PKCS_11) and use custom logic for managing CA certificates, the package [ca-certificates-utils](https://archlinux.org/packages/?name=ca-certificates-utils) provides the [update-ca-trust(8)](https://man.archlinux.org/man/update-ca-trust.8) script. It copies CA certificates obtained through the centralized interface to `/etc/ca-certificates/extracted/` and `/etc/ssl/certs/`.

### An overview of mechanisms for loading a default set of CA certificates

| Implementation | Mechanism | Arch Linux configuration |
|---|---|---|
| [OpenSSL](OpenSSL.md) | Provides API functions that load the certificates from a hardcoded directory or file. [SSL_CTX_set_default_verify_paths(3)](https://man.archlinux.org/man/SSL_CTX_set_default_verify_paths.3). | A default file is `/etc/ssl/cert.pem`, a default directory is `/etc/ssl/certs/`. |
| [GnuTLS](GnuTLS.md) | Provides an API function that loads the certificates from a hardcoded directory, file, or [configured](https://man.archlinux.org/man/pkcs11.conf.5) [PKCS #11](https://en.wikipedia.org/wiki/PKCS_11) modules. In the last case, a hardcoded [URL](https://tools.ietf.org/html/rfc7512) allows to load either an arbitrary trusted certificate, or trusted CA certificates on modules, marked with `trust-policy: yes`, optionally with additional filtration criteria. [\[1\]](https://www.gnutls.org/manual/gnutls.html#Installing-for-a-software-distribution), [\[2\]](https://gnutls.org/reference/gnutls-gnutls.html#gnutls-certificate-set-x509-system-trust). | Loads all trusted CA certificates from [configured](https://man.archlinux.org/man/pkcs11.conf.5) [PKCS #11](https://en.wikipedia.org/wiki/PKCS_11) modules, marked with `trust-policy: yes`. |
| [Network Security Services](Network_Security_Services.md) | Automatically loads the certificates from a dynamically configured list of [PKCS #11](https://en.wikipedia.org/wiki/PKCS_11) modules, managed with a dedicated API. Configuration can be stored in any directory, pointed by a user. The list always contains the built-in module that stores objects in the same user-provided directory. [\[3\]](https://wiki.mozilla.org/SecurityEngineering/Certificate_Verification#Trust_Anchors), [modutil(1)](https://man.archlinux.org/man/modutil.1). |  |
| [mbed TLS](Mbed_TLS.md) | A user should load the certificates. [\[4\]](https://tls.mbed.org/kb/how-to/mbedtls-tutorial). |  |
| [LibreSSL](https://en.wikipedia.org/wiki/LibreSSL) | Provides an API function that loads the certificates from a hardcoded directory or file. [libressl-SSL_CTX_load_verify_locations(3)](https://man.archlinux.org/man/libressl-SSL_CTX_load_verify_locations.3). | A default file is `/etc/libressl/cert.pem`, a default directory is `/etc/libressl/certs/`. |

> **Note:** Currently [LibreSSL](https://en.wikipedia.org/wiki/LibreSSL) uses its own set of CA certificates. See [archlinux/packaging/packages/libressl#1](https://gitlab.archlinux.org/archlinux/packaging/packages/libressl/-/issues/1).

## Trust management

For trust management the [trust(1)](https://man.archlinux.org/man/trust.1) utility is provided. The utility operates on a list of [PKCS #11](https://en.wikipedia.org/wiki/PKCS_11) modules with the `trust-policy: yes` setting, sorted by the `priority:` setting. See [pkcs11.conf(5)](https://man.archlinux.org/man/pkcs11.conf.5) for details about configuration of modules.

> **Note:** You should always run [update-ca-trust(8)](https://man.archlinux.org/man/update-ca-trust.8) after changing a trust store to make the changes visible to libraries that do not support [PKCS #11](https://en.wikipedia.org/wiki/PKCS_11) interface.

> **Tip:** You can also use universal tools for working with [PKCS #11](https://en.wikipedia.org/wiki/PKCS_11) modules, such as [p11tool(1)](https://man.archlinux.org/man/p11tool.1) or [pkcs11-tool(1)](https://man.archlinux.org/man/pkcs11-tool.1).

### List trust store items

```
$ trust list
```

### Add a certificate to a trust store

```
# trust anchor certificate.crt
```

The certificate should be in the [persistence](https://github.com/p11-glue/p11-kit/blob/master/doc/internal/persist-format.txt), DER or PEM format (including the **OpenSSL**-specific *trusted certificate* format). This command stores the certificate in the first writable token found by querying the list of modules.

> **Warning:** This allows anyone with access to the private key to intercept all of your TLS traffic. See [HTTPS MITM proxy](Proxy_server.md#https-mitm-proxies).

### Remove a certificate from a trust store

```
$ trust anchor --remove 'pkcs11:id=%00%11%22%33%44%55%66%77%88%99%AA%BB%CC%DD%EE%FF%00%11%22%33;type=cert'
```

### Override default trust

The default trust store `p11-kit-trust.so` includes a blocklist directory at `/etc/ca-certificates/trust-source/blocklist/` and certificates in it will be treated as distrusted for all purposes.

The token representing certificates in `/usr/share/ca-certificates/trust-source/` is always write-protected. To distrust a default certificate authority it can be extracted to the system's blocklist:

```
$ trust extract --format=pem-bundle --filter='pkcs11:id=%00%11%22%33%44%55%66%77%88%99%AA%BB%CC%DD%EE%FF%00%11%22%33;type=cert' /etc/ca-certificates/trust-source/blocklist/untrusted_authority.pem
```

Alternatively, an already extracted certificate may also be copied to the blocklist from the `/etc/ca-certificates/extracted/cadir/` path. See [update-ca-trust(8) § SOURCE CONFIGURATION](https://man.archlinux.org/man/update-ca-trust.8#SOURCE_CONFIGURATION) for further information.

## Obtaining a certificate

The first step is to generate a private key. Before generating the key, set a restrictive file mode creation mask with [umask](Umask.md) (for example `077`). This ensures that the keys written by *openssl* are read-protected.

> **Note:** Unlike in other Linux distributions, the [openssl](https://archlinux.org/packages/?name=openssl) package in Arch does not properly safeguard the `/etc/ssl/private` directory, so a umask is needed. See [archlinux/packaging/packages/openssl#1](https://gitlab.archlinux.org/archlinux/packaging/packages/openssl/-/issues/1).

Keys can use either [elliptic curve](https://en.wikipedia.org/wiki/Elliptic-curve_cryptography) or [RSA](https://en.wikipedia.org/wiki/RSA_%28cryptosystem%29) algorithms.

Elliptic curves are newer algorithms and are becoming increasingly adopted for modern systems. A 256-bit elliptic curve key is expected to provide sufficient security through the year 2030 [\[5\]](https://www.keylength.com/en/compare/). [Curve25519](https://en.wikipedia.org/wiki/Curve25519) is an elliptic curve algorithm which has good security and performance properties.

RSA is an older cryptosystem and has higher compatibility, especially with clients that do not support recent versions of TLS. However, RSA relies on [factorization](https://en.wikipedia.org/wiki/Integer_factorization), which is an area of cryptography which may be becoming weaker due to the development of faster factorization algorithms [\[6\]](https://blog.cloudflare.com/a-relatively-easy-to-understand-primer-on-elliptic-curve-cryptography/). A 2048-bit RSA private key is expected to provide security through most of the 2020s [\[7\]](https://www.keylength.com/en/compare/). A 4096-bit RSA private key is expected to provide security for longer (barring major advancements in factorization), but has a very large performance impact. The performance difference can be benchmarked with `openssl speed rsa2048 rsa4096` [\[8\]](https://webmasters.stackexchange.com/questions/84838/performance-4096-bit-rsa-key-compared-to-2048-bit-rsa-key).

After the key is generated, a certificate can be obtained from a certificate authority with a [Certificate Signing Request](https://en.wikipedia.org/wiki/Certificate_signing_request) (CSR), or a certificate may be [self-signed](https://en.wikipedia.org/wiki/Self-signed_certificate). While self-signed certificates can be generated easily, clients will reject them by default, meaning that every client needs to be configured to trust the self-signed certificate.

For the actual generation commands refer to the article of the used implementation:

- [OpenSSL#Usage](OpenSSL.md#usage)
- [GnuTLS#Usage](GnuTLS.md#usage)
- [Network Security Services#Usage](Network_Security_Services.md#usage)
- [mbed TLS#Usage](Mbed_TLS.md#usage)

> **Tip:**
> - You can get free trusted certificates from the [Let's Encrypt](https://letsencrypt.org/) certificate authority with [ACME](Transport_Layer_Security.md#acme-clients).
> - You can make locally trusted development certificates with the [mkcert](https://archlinux.org/packages/?name=mkcert) tool. See also [Certificates for localhost](https://letsencrypt.org/docs/certificates-for-localhost/).

## Server-side recommendations

Because there are [various attacks against TLS](https://en.wikipedia.org/wiki/Transport_Layer_Security#Attacks_against_TLS.2FSSL) the best practices should be considered:

- [Disable SSLv3](https://web.archive.org/web/20180311144612/https://disablessl3.com/) to prevent the [POODLE](https://en.wikipedia.org/wiki/POODLE) attack.
- [weakdh.org's Guide to Deploying Diffie-Hellman for TLS](https://weakdh.org/sysadmin.html)
- [Mozilla's Server Side TLS article](https://wiki.mozilla.org/Security/Server_Side_TLS)
- [SSL Labs' SSL and TLS Deployment Best Practices](https://github.com/ssllabs/research/wiki/SSL-and-TLS-Deployment-Best-Practices)
- [Recommended TLS/SSL configurations for popular services](https://cipherlist.eu/)

### Checking TLS

Programs to check TLS:

- [testssl.sh](https://archlinux.org/packages/?name=testssl.sh)
- [Nmap](Nmap.md)
- [OpenSSL](OpenSSL.md)
- [cipherscan](https://github.com/mozilla/cipherscan)

Websites to check TLS:

- <https://dev.ssllabs.com/ssltest/> (only HTTPS)
- <https://www.checktls.com/> (only email)
- <https://www.immuniweb.com/ssl/> (any port)
- <https://tls.imirhil.fr/tls> (any port)

## Miscellaneous

### ACME clients

The [Automated Certificate Management Environment](https://en.wikipedia.org/wiki/Automated_Certificate_Management_Environment) (ACME) protocol lets you request valid X.509 certificates from [certificate authorities](https://en.wikipedia.org/wiki/Certificate_authority), like [Let's Encrypt](https://letsencrypt.org/).

See also [List of ACME clients](https://letsencrypt.org/docs/client-options/).

- **acme-cli** — Yet another Letsencrypt (ACME) client using Ruby.
  <https://github.com/zealot128/ruby-acme-cli> || [acme-cli](https://aur.archlinux.org/packages/acme-cli/) (AUR)

- **acme-tiny** — A 200-line Python script to issue and renew TLS certs from Let's Encrypt.
  <https://github.com/diafygi/acme-tiny> || [acme-tiny](https://archlinux.org/packages/?name=acme-tiny)

- **[acme.sh](Acme.sh.md)** — A pure Unix shell script ACME client.
  <https://github.com/acmesh-official/acme.sh> || [acme.sh](https://archlinux.org/packages/?name=acme.sh)

- **acmetool** — An easy-to-use ACME CLI, written in Go.
  <https://github.com/hlandau/acme> || [acmetool](https://aur.archlinux.org/packages/acmetool/) (AUR)

- **[Certbot](Certbot.md)** — ACME client recommended by Let's Encrypt, written in Python.
  <https://github.com/certbot/certbot> || [certbot](https://archlinux.org/packages/?name=certbot)

- **dehydrated** — ACME client, including support for wildcard certificates! Written in Bash.
  <https://github.com/lukas2511/dehydrated> || [dehydrated](https://archlinux.org/packages/?name=dehydrated)

- **getssl** — ACME client, written in Bash.
  <https://github.com/srvrco/getssl> || [getssl](https://aur.archlinux.org/packages/getssl/) (AUR)

- **lego** — Lets Encrypt client and ACME library, written in Go.
  <https://github.com/go-acme/lego> || [lego](https://archlinux.org/packages/?name=lego)

- **manuale** — A fully manual Let's Encrypt client, written in Python.
  <https://github.com/veeti/manuale> || [manuale](https://aur.archlinux.org/packages/manuale/) (AUR)

- **ruby-acme-client** — A Ruby client for the letsencrypt's ACME protocol.
  <https://github.com/unixcharles/acme-client> || [ruby-acme-client](https://aur.archlinux.org/packages/ruby-acme-client/) (AUR)

- **simp_le** — Simple Let's Encrypt client, written in Python.
  <https://github.com/zenhack/simp_le> || [simp_le-git](https://aur.archlinux.org/packages/simp_le-git/) (AUR)

### OCSP

The [Online Certificate Status Protocol](https://en.wikipedia.org/wiki/Online_Certificate_Status_Protocol) (OCSP) is supported by [Firefox](Firefox.md). [Chromium](Chromium.md) has its own mechanism[\[9\]](https://dev.chromium.org/Home/chromium-security/crlsets).

See also [ocsptool(1)](https://man.archlinux.org/man/ocsptool.1) by GnuTLS and [ocsp(1ssl)](https://man.archlinux.org/man/ocsp.1ssl) by OpenSSL.

### HSTS

The [HTTP Strict Transport Security](https://en.wikipedia.org/wiki/HTTP_Strict_Transport_Security) (HSTS) mechanism is supported by Firefox, Chromium and [wget](Wget.md) (`~/.wget-hsts`).

### DNS CAA

See [Wikipedia:DNS Certification Authority Authorization](https://en.wikipedia.org/wiki/DNS_Certification_Authority_Authorization).

## See also

- [Gentoo:Certificates](https://wiki.gentoo.org/wiki/Certificates)
- [A note about SSL/TLS trusted certificate stores, and platforms (OpenSSL and GnuTLS)](https://www.happyassassin.net/2015/01/12/a-note-about-ssltls-trusted-certificate-stores-and-platforms/)
- [PKCS #11 Cryptographic Token Interface Usage Guide](https://docs.oasis-open.org/pkcs11/pkcs11-ug/v2.40/pkcs11-ug-v2.40.html)
