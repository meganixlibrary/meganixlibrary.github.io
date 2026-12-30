---
title: "rkhunter"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Rkhunter"
license: "GFDL-1.3-or-later"
categories: ["Intrusion detection"]
revision: 853595
updated: "2025-11-20"
---

# rkhunter

**Related articles**

- [Security](Security.md)
- [List of applications/Security](List_of_applications/Security.md)
- [AIDE](AIDE.md)

**rkhunter** (Rootkit Hunter) is a security monitoring tool for POSIX compliant systems. It scans for rootkits, and other possible vulnerabilities. It does so by searching for the default directories (of rootkits), misconfigured permissions, hidden files, kernel modules containing suspicious strings, and comparing hashes of important files with known good ones.

It is written in [Bash](Bash.md), to allow for portability, and can run on most UNIX-based systems.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [rkhunter](https://archlinux.org/packages/?name=rkhunter) package.

## Configuration

### Initial setup

Prior to running rkhunter for the first time, update the *file properties database*:

```
# rkhunter --propupd
```

### Important files

The main configuration file is located at `/etc/rkhunter.conf`.

By default, a log of the last system check will be placed at `/var/log/rkhunter.log`.

## Usage

See [rkhunter(8)](https://man.archlinux.org/man/rkhunter.8) for full details.

### Basic commands

To update the file properties database:

```
# rkhunter --propupd
```

It is necessary to ensure that the rkhunter data files are kept up-to-date by running:

```
# rkhunter --update
```

To run a system check:

```
# rkhunter --check --sk
```

To validate the configuration file(s):

```
# rkhunter --config-check
```

## Troubleshooting

### False positives

Out of the box, Rootkit Hunter will throw up some false warnings during the file properties check. This occurs because a few of the core utilities have been replaced by scripts. These warnings can be muted through white-listing:

`/etc/rkhunter.conf`
```
SCRIPTWHITELIST=/usr/bin/egrep
SCRIPTWHITELIST=/usr/bin/fgrep
SCRIPTWHITELIST=/usr/bin/ldd
SCRIPTWHITELIST=/usr/bin/vendor_perl/GET
```

## See also

### External documentation

- [Rootkit Hunter Homepage](https://rkhunter.sourceforge.net/)
- [Rootkit Hunter README](https://sourceforge.net/p/rkhunter/rkh_code/ci/master/tree/files/README)
- [Rootkit Hunter FAQ](https://sourceforge.net/p/rkhunter/rkh_code/ci/master/tree/files/FAQ)

### Related Wikipedia pages

- [rkhunter](https://en.wikipedia.org/wiki/rkhunter)
- [Host-based intrusion detection system (HIDS)](https://en.wikipedia.org/wiki/Host-based_intrusion_detection_system)
- [Intrusion detection system (IDS)](https://en.wikipedia.org/wiki/Intrusion_detection_system)
