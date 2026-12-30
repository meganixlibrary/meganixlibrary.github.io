---
title: "nix.conf: Available settings: ssl-cert-file"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-ssl-cert-file"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: ssl-cert-file

The path of a file containing CA certificates used to authenticate `https://` downloads. Nix by default uses the first of the following files that exists:

1.  `/etc/ssl/certs/ca-certificates.crt`
2.  `/nix/var/nix/profiles/default/etc/ssl/certs/ca-bundle.crt`

The path can be overridden by the following environment variables, in order of precedence:

1.  `NIX_SSL_CERT_FILE`
2.  `SSL_CERT_FILE`

**Default:** *machine-specific*
