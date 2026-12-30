---
title: "SSL Certificates"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/SSL_Certificates"
license: "MIT"
updated: "2026-01-22"
revision: 29530
categories: ["Security", "Networking"]
---

# SSL Certificates

TLS/SSL Certificates, also called [public key certificates](https://en.wikipedia.org/wiki/Public_key_certificate), are files that verify the authenticity of a website or other online entity. They contain the public key of the certificate holder and are issued by trusted certificate authorities to enable secure, encrypted communications between clients and servers.

## Obtain new certificates

See [ACME](ACME.md).

## Installation

To add additional trusted root certificates, use one or both of the following options:

```nix
security.pki.certificates = [ "<insert_certificate_text_here>" ];

security.pki.certificateFiles = [
  /path/to/cert1
  /path/to/cert2
];
```

The first option is a list of strings, whereas the second is a list of filesystem paths.
