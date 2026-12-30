---
title: "acme.sh"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Acme.sh"
license: "GFDL-1.3-or-later"
categories: ["Networking", "Encryption", "Commands"]
revision: 832316
updated: "2025-04-19"
---

# acme.sh

[acme.sh](https://github.com/acmesh-official/acme.sh) is an [ACME](Transport_Layer_Security.md#acme-clients) client written purely in [shell](Command-line_shell.md) script. It implements the full ACME protocol and supports, for example, IPv6 and wildcard certificates.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [acme.sh](https://archlinux.org/packages/?name=acme.sh) package, and [socat](https://archlinux.org/packages/?name=socat) if you want to use the standalone mode.

## Usage

The package does not provide man pages, but a [wiki](https://github.com/acmesh-official/acme.sh/wiki/) for usage. Executing `acme.sh --help` outputs a long list of commands and parameters.

There are three basic steps involved:

1. Requesting a certificate to be issued.
2. Installing the issued certificate, to make it useful.
3. Maintaining the certificate over time.

as covered with below examples.

### Issuing a new cert

You can specify any domain with the `-d` option.

> **Tip:** You might want to [specify](https://community.letsencrypt.org/t/the-acme-sh-will-change-default-ca-to-zerossl-on-august-1st-2021/144052) Let's Encrypt as your default CA, as acme.sh uses ZeroSSL as its default CA effective from 2021-08-01.

The `acme.sh` script support different modes. Examples for modes and options to be specified are:

- Webroot mode:
  ```
  $ acme.sh --issue -d example.com -d www.example.com -d cp.example.com -d '*.example.com' -w /home/wwwroot/example.com
  ```
- Standalone mode, by adding `--standalone` if no web server is running (requires [socat](https://archlinux.org/packages/?name=socat) installed):
  ```
  $ acme.sh --issue --standalone -d example.com -d www.example.com -d cp.example.com
  ```
- Nginx mode
  ```
  $ acme.sh --issue --nginx -d example.com -d www.example.com -d cp.example.com
  ```
- [DNS mode](https://github.com/acmesh-official/acme.sh/wiki/dnsapi):
  ```
  $ acme.sh --issue -d example.com -d '*.example.com' --dns dns_he
  ```

The project's wiki lists [more examples](https://github.com/acmesh-official/acme.sh/wiki/How-to-issue-a-cert).

### Install the cert to Apache/Nginx etc

Nginx:

```
$ acme.sh --install-cert -d example.com \
   --key-file         /path/to/keyfile/in/nginx/key.pem  \
   --fullchain-file /path/to/fullchain/nginx/cert.pem \
   --reloadcmd    "systemctl force-reload nginx"
```

Apache:

```
$ acme.sh --install-cert -d example.com \
   --cert-file        /path/to/certfile/in/apache/cert.pem  \
   --key-file         /path/to/keyfile/in/apache/key.pem  \
   --fullchain-file /path/to/fullchain/certfile/apache/fullchain.pem \
   --reloadcmd    "systemctl force-reload httpd"
```

### Maintaining a cert

The certs will be renewed every 60 days. To run `acme.sh` regularly, a [systemd timer](https://github.com/acmesh-official/acme.sh/wiki/Using-systemd-units-instead-of-cron) may be set up.

## See also

- [Project homepage](https://github.com/acmesh-official/acme.sh) and [wiki](https://github.com/acmesh-official/acme.sh/wiki/) for its documentation.
- [acme-tiny](https://github.com/diafygi/) offers several related utilities, as well as additional general ACME documentation.
- [lacme](https://git.guilhem.org/lacme/about/) is a small ACME client written with process isolation and minimal privileges in mind.
