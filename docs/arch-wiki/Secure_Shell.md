---
title: "Secure Shell"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Secure_Shell"
license: "GFDL-1.3-or-later"
aliases: ["SSH", "Ssh"]
categories: ["Secure Shell"]
revision: 888805
updated: "2026-10-26"
---

# Secure Shell

**Related articles**

- [SSHFS](SSHFS.md)
- [Mosh](Mosh.md)
- [Tailscale](Tailscale.md)
- [VPN over SSH](VPN_over_SSH.md)

> **This article or section is a candidate for merging with [OpenSSH](OpenSSH.md).** **Notes:** Ambiguation of questionable value (Discuss in [Talk:Secure_Shell#Remove ambiguation](https://wiki.archlinux.org/title/Talk:Secure_Shell#Remove_ambiguation))

According to [Wikipedia](https://en.wikipedia.org/wiki/Secure_Shell):

Secure Shell (SSH) is a cryptographic network protocol for operating network services securely over an unsecured network. Its most notable applications are remote login and command-line execution.

Examples of services that can use SSH are [Git](Git.md), [rsync](Rsync.md) and [X11 forwarding](OpenSSH/tips-and-tricks.md#x11-forwarding). Services that always use SSH are [SCP and SFTP](SCP_and_SFTP.md).

An SSH server, by default, listens on the standard TCP port 22. An SSH client program is typically used for establishing connections to an *sshd* daemon accepting remote connections. Both are commonly present on most modern operating systems, including macOS, GNU/Linux, Solaris and OpenVMS. Proprietary, freeware and open source versions of various levels of complexity and completeness exist.

## Software

- **[Dropbear](Dropbear.md)** — Lightweight SSH server. The command-line SSH client is named [dbclient(1)](https://man.archlinux.org/man/dbclient.1).
  <https://matt.ucc.asn.au/dropbear/dropbear.html> || [dropbear](https://archlinux.org/packages/?name=dropbear)

- **[OpenSSH](OpenSSH.md)** — Premier connectivity tool for remote login with the SSH protocol
  <https://www.openssh.com/portable.html> || [openssh](https://archlinux.org/packages/?name=openssh)

### Server only

- **TinySSH** — A minimalistic SSH server which implements only a subset of SSHv2 features; glibc as its single dependency.
  <https://tinyssh.org/> || [tinyssh](https://archlinux.org/packages/?name=tinyssh)

### Client only

- **[PuTTY](PuTTY.md)** — A terminal integrated SSH/Telnet client
  <https://www.chiark.greenend.org.uk/~sgtatham/putty/> || [putty](https://archlinux.org/packages/?name=putty)

## Securing

See [Security#SSH](Security/network-and-firewalls.md#ssh).

## See also

- [Terminal multiplexers](Category/Terminal_multiplexers.md) (often used over SSH)
- [Wikipedia:Comparison of SSH clients](https://en.wikipedia.org/wiki/Comparison_of_SSH_clients)
- [Wikipedia:Comparison of SSH servers](https://en.wikipedia.org/wiki/Comparison_of_SSH_servers)
- [SSH Key Fingerprint formats](https://blog.webernetz.net/ssh-key-fingerprints/)
