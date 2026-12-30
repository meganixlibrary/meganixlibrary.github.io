---
title: "Sieve filters"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sieve_filters"
license: "GFDL-1.3-or-later"
categories: ["Mail server", "Programming languages"]
revision: 867969
updated: "2026-03-02"
---

# Sieve filters

[Sieve](https://en.wikipedia.org/wiki/Sieve_%28mail_filtering_language%29) is a programming language that can be used to create filters for email on mail server.

## Servers

[pigeonhole](https://archlinux.org/packages/?name=pigeonhole) can be used with [Dovecot](Dovecot.md). It implements the ManageSieve protocol (specifically [RFC 5804](https://tools.ietf.org/html/rfc5804)).

## Client tools

To manage sieve filters remotely, clients exist for servers implementing the ManageSieve protocol ([RFC 5804](https://tools.ietf.org/html/rfc5804)).

- **sieve-connect** — Client for the MANAGESIEVE protocol
  <https://github.com/philpennock/sieve-connect> || [sieve-connect](https://archlinux.org/packages/?name=sieve-connect)

- **Sieve Script Editor** — A graphical client for the ManageSieve protocol for securely managing Sieve Script on a remote IMAP server
  <https://github.com/thsmi/sieve> || [sieve-app-bin](https://aur.archlinux.org/packages/sieve-app-bin/) (AUR)

### sieve-connect

To connect:

```
$ sieve-connect -s mail.example.com -u user@example.com
```

Then the help is short and explicit:

```
> help
```
