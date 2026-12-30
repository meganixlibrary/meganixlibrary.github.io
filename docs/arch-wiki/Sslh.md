---
title: "Sslh"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sslh"
license: "GFDL-1.3-or-later"
categories: ["Networking"]
revision: 809694
updated: "2024-05-30"
---

# Sslh

> **This article or section is a candidate for merging with [List of applications/Security](List_of_applications/Security.md).** **Notes:** Roughly duplicates [upstream documentation](https://www.rutschle.net/tech/sslh/README.html), does not even explain in which use case this is interesting or applicable. (Discuss in [Talk:Sslh](https://wiki.archlinux.org/title/Talk:Sslh))

[sslh](https://www.rutschle.net/tech/sslh/README.html) is a ssl/ssh multiplexer.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [sslh](https://archlinux.org/packages/?name=sslh) package.

## Configuration

The default configuration file is located at `/etc/sslh.cfg`, which supports `ssh`, `openvpn`, `xmpp`, `http`, `ssl`, and `anyprot` protocols.

2 additional configuration files are included in the package:

- `/usr/share/doc/sslh/basic.cfg`, which is a basic configuration file that should provide sensible values for "standard" setup.
- `/usr/share/doc/sslh/example.cfg`, which is provided as documentation to show what is possible. It should not be used as-is, and probably should not be used as a starting point for a working configuration.

## Usage

[Start/enable](Help/Reading.md#control-of-systemd-units) `sslh-fork.service` or `sslh-select.service`, depending on which option is right for your server:

- `sslh-fork` forks a new process for each incoming connection. It is well-tested and very reliable, but incurs the overhead of many processes. If you're going to use `sslh` for a "small" setup (less than a dozen SSH connections and a low-traffic HTTPS server), then `sslh-fork` is probably the best option for you.
- `sslh-select` uses only one thread, which monitors all connections at once. It is more recent and less tested, but the main process only incurs a 16 byte overhead per connection. However, if it stops then you will lose all non-forked connections, which means you can only upgrade it remotely if the necessary connections are set to fork mode. If you're going to use `sslh` on a "medium" setup (a few thousand SSH connections, and another few thousand SSL connections), `sslh-select` will be the most suitable option.
- `sslh-ev` is the most recent option, introduced in version 2.0. It's almost functionally identical to `sslh-select`, but uses [libev](https://archlinux.org/packages/?name=libev) to scale much higher, making it ideal if you have a very large site (tens of thousands of connections).

## See also

- [Difference between sslh-fork and sslh-select](https://github.com/yrutschle/sslh/blob/master/doc/INSTALL.md#binaries)
- [basic.cfg](https://github.com/yrutschle/sslh/blob/master/basic.cfg)
- [example.cfg](https://github.com/yrutschle/sslh/blob/master/example.cfg)
