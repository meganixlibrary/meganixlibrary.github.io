---
title: "FireHOL"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/FireHOL"
license: "GFDL-1.3-or-later"
categories: ["Firewalls"]
revision: 847842
updated: "2025-10-02"
---

# FireHOL

[FireHOL](https://firehol.org) is a language (and a program to run it) to build secure, stateful firewalls from easy to understand, human-readable configuration files. The configuration stays readable even for very complex setups. In the background it interfaces with [iptables](Iptables.md) (IPv4/IPv6).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [firehol](https://aur.archlinux.org/packages/firehol/) (AUR) package.

## Configuration

### Initial Auto Configuration

Firehol comes with its own firewall wizard. All traffic is allowed by default. Using the wizard is the first step to get a basic firewall configuration which automatically detects all open port and interfaces running on the system.

```
# firehol wizard > /tmp/firehol.conf
```

The configuration is well documented. After finishing editing move it to `/etc/firehol/firehol.conf`. Then test run it with the command

```
# firehol try
```

You have 30 seconds before those changes are undone and if everything works as expected, you can make it permanent by [starting](Help/Reading.md#control-of-systemd-units) and [enabling](Help/Reading.md#control-of-systemd-units) `firehol.service`

> **This article or section needs expansion.** **Reason:** stub (Discuss in [Talk:FireHOL](https://wiki.archlinux.org/title/Talk:FireHOL))

A good way to start learning its scripting declarations is by copying an [Firehol example configuration](https://firehol.org/#firehol).

The configuration file is bash file and has 3 parts:

- helper
- interface
- router

## Usage

You can test the configuration file's correctness by issuing:

```
# firehol try
```

or

```
# firehol nofast try
```

If the configuration is working, [start/enable](Help/Reading.md#control-of-systemd-units) the `firehol.service`.

> **Tip:**
> - The package also includes [FireQOS](https://firehol.org/#fireqos), a helper for [Advanced traffic control](Advanced_traffic_control.md). It is packaged with its own `fireqos.service`.
> - The [netdata](https://archlinux.org/packages/?name=netdata) application for traffic monitoring, created by the same project authors, also is available. See [Netdata](https://github.com/firehol/netdata) for more information.
