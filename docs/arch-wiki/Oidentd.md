---
title: "Oidentd"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Oidentd"
license: "GFDL-1.3-or-later"
categories: ["Networking"]
revision: 886926
updated: "2026-10-05"
---

# Oidentd

*oidentd* is an [ident](https://en.wikipedia.org/wiki/Ident_protocol) ([RFC:1413](https://tools.ietf.org/html/rfc1413) compliant) daemon that runs on Linux, Darwin, FreeBSD, OpenBSD, NetBSD and Solaris. *oidentd* can handle IP masqueraded/NAT connections on Linux, Darwin, FreeBSD (ipf only), OpenBSD and NetBSD. *oidentd* has a flexible mechanism for specifying ident responses. Users can be granted permission to specify their own ident responses. Responses can be specified according to host and port pairs.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [oidentd](https://archlinux.org/packages/?name=oidentd) package.

## Configuration

With no global nor user configuration file(s), the users' ident replies will be that of their login name. This makes configuration files optional. See [oidentd.conf(5)](https://man.archlinux.org/man/oidentd.conf.5) for more detail.

### Global configuration

You may create the global configuration file `/etc/oidentd.conf`.

According to the manual, the following is suitable for a global configuration.

`/etc/oidentd.conf`
```
default {
     default {
          deny spoof
          deny spoof_all
          deny spoof_privport
          allow random
          allow random_numeric
          allow numeric
          allow hide
     }
}
user root {
     default {
          force reply "UNKNOWN"
     }
}
```

Which says, "Grant all users the ability to generate random numeric ident replies, the ability to generate numeric ident replies, and the ability to hide their identities on all ident queries. Explicitly deny the ability to spoof ident responses. And reply with \`UNKNOWN' for all successful ident queries for root."

### User configuration

Additionally and/or alternatively, each user may create their own local configuration file, `$HOME/.oidentd.conf`.

`~/.oidentd.conf`
```
global { reply "unknown" }
to irc.example.org { reply "example" }
```

Which says, "Reply with \`unknown' to all successful ident lookups, but reply with \`example' to ident lookups for connections to irc.example.org."

The global configuration file will dictate what works in the user's local configuration file.

## Starting oidentd

With *oidentd* installed and configured, [start](Help/Reading.md#control-of-systemd-units) `oidentd.socket` to start the daemon. If you want to have *oidentd* start up automatically every time you start your computer, then you need to [enable](Help/Reading.md#control-of-systemd-units) `oidentd.socket`.

> **Note:** If you have a firewall, make sure port `TCP/113` is open for both your router and computer.
