---
title: "Gobby"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gobby"
license: "GFDL-1.3-or-later"
categories: ["Office"]
revision: 882062
updated: "2026-07-22"
---

# Gobby

From the [project web page](https://gobby.github.io/):

Gobby is a collaborative editor supporting multiple documents in one session and a multi-user chat.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [gobby](https://archlinux.org/packages/?name=gobby) package.

To run the Infininote server protocol without the Gobby front end install [libinfinity](https://archlinux.org/packages/?name=libinfinity).

## Infininote usage

To start the server portion, run

```
$ infinoted-0.7 --security-policy=no-tls
```

The server only needs to be running on one machine.

Then, run the Gobby client and connect to the server via IP or localhost.

If you would rather have encryption, TLS is available. Use:

```
$ infinoted-0.7 --create-key --create-certificate -k key.pem  -c cert.pem
```

The keys creation is automatic, and you can launch the server just using:

```
$ infinoted-0.7 -k key.pem  -c cert.pem
```

## See also

- [Gobby GitHub wiki](https://github.com/gobby/gobby/wiki)
