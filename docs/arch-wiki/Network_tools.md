---
title: "Network tools"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_tools"
license: "GFDL-1.3-or-later"
categories: ["Networking", "Lists of software"]
revision: 881953
updated: "2026-07-20"
---

# Network tools

**Related articles**

- [Nmap](Nmap.md)
- [Telnet](Telnet.md)
- [Wireshark](Wireshark.md)

This page lists various network tools. [ping](Network_configuration.md#ping) and [ip](Network_configuration.md#iproute2) are covered by [Network configuration](Network_configuration.md).

## Traceroute

[Traceroute](https://en.wikipedia.org/wiki/Traceroute) is a tool to display the path of packets across an IP network.

There are several implementations available:

- [tracepath(8)](https://man.archlinux.org/man/tracepath.8) from [iputils](https://archlinux.org/packages/?name=iputils) (required by [base](https://archlinux.org/packages/?name=base))
- [traceroute(8)](https://man.archlinux.org/man/traceroute.8) from [traceroute](https://archlinux.org/packages/?name=traceroute)
- **MTR** — Combines the functionality of *traceroute* and *ping* into one tool.
  <https://www.bitwizard.nl/mtr/> || [mtr](https://archlinux.org/packages/?name=mtr), [mtr-gtk](https://archlinux.org/packages/?name=mtr-gtk)

## Netcat

See also [Wikipedia:Netcat](https://en.wikipedia.org/wiki/Netcat).

- **Ncat** — Netcat implementation from Nmap project.
  <https://nmap.org/ncat/> || [nmap](https://archlinux.org/packages/?name=nmap)

- **OpenBSD netcat** — TCP/IP swiss army knife. OpenBSD variant, with more features.
  <https://packages.debian.org/sid/netcat-openbsd> || [openbsd-netcat](https://archlinux.org/packages/?name=openbsd-netcat)

A more complex alternative is [socat](https://archlinux.org/packages/?name=socat).

## Whois

See also [Wikipedia:WHOIS](https://en.wikipedia.org/wiki/WHOIS). Since the 28 January 2025, registrars are [no longer required to offer a WHOIS service](https://www.icann.org/en/contracted-parties/registry-operators/global-amendments/2023-global-amendments). See [#RDAP](Network_tools.md#rdap) for its replacement.

- **whois** — Intelligent WHOIS client.
  <https://github.com/rfc1036/whois> || [whois](https://archlinux.org/packages/?name=whois)

- **jwhois** — An Internet Whois client
  <https://www.gnu.org/software/jwhois/> || [jwhois](https://aur.archlinux.org/packages/jwhois/) (AUR)

## RDAP

[Registration Data Access Protocol](https://en.wikipedia.org/wiki/Registration_Data_Access_Protocol) ([STD 95](https://www.rfc-editor.org/info/std95)) is a newer protocol that officially replaces the WHOIS protocol [per ICANN's 2023 Global Amendments](https://www.icann.org/en/contracted-parties/registry-operators/global-amendments/2023-global-amendments).

> **Note:** While gTLD registrars are required to implement RDAP as of the 03 February 2024, not all ccTLD do so. See the [deployment dashboard on rdap.org](https://deployment.rdap.org/) for the list of ccTLD with and without RDAP support. For TLDs that do not implement RDAP, you should use [#Whois](Network_tools.md#whois) instead.

- **OpenRDAP** — Command line RDAP client implementation in Go.
  <https://www.openrdap.org/> || [openrdap-client](https://aur.archlinux.org/packages/openrdap-client/) (AUR)

- **ICANN RDAP** — ICANN implementation of the Registry Data Access Protocol (RDAP)
  <https://github.com/icann/icann-rdap> || [icann-rdap](https://aur.archlinux.org/packages/icann-rdap/) (AUR)

## inetd

Arch Linux does not have [inetd](https://en.wikipedia.org/wiki/inetd) but you can use [systemd](https://0pointer.net/blog/projects/inetd.html) or [xinetd](https://en.wikipedia.org/wiki/xinetd) ([xinetd](https://aur.archlinux.org/packages/xinetd/) (AUR)) instead.

## See also

- [List of applications/Security#Network security](List_of_applications/Security.md#network-security)
