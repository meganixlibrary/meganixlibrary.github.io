---
title: "AIDE"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/AIDE"
license: "GFDL-1.3-or-later"
categories: ["Intrusion detection"]
revision: 857405
updated: "2025-12-20"
---

# AIDE

[Advanced Intrusion Detection Environment](https://en.wikipedia.org/wiki/Advanced_Intrusion_Detection_Environment) (AIDE) is a host-based intrusion detection system (HIDS) for checking the integrity of files. It does this by creating a baseline database of files on an initial run, and then checks this database against the system on subsequent runs. File properties that can be checked against include inode, permissions, modification time, file contents, etc.

AIDE only does file integrity checks. It does not check for rootkits or parse logfiles for suspicious activity, like some other [HIDS](List_of_applications/Security.md#threat-and-vulnerability-detection) (such as OSSEC) do. For these features, you can use an additional HIDS (see [\[1\]](https://www.la-samhna.de/library/scanners.html) for a possibly biased comparison), or use standalone rootkit scanners ([rkhunter](Rkhunter.md), chkrootkit) and log monitoring solutions ([logwatch](Logwatch.md), logcheck).

## Installation

You can [install](Help/Reading.md#installation-of-packages) the [aide](https://aur.archlinux.org/packages/aide/) (AUR) package, or you can instead install [aide-selinux](https://aur.archlinux.org/packages/aide-selinux/) (AUR) if you want to use it in a system with [SELinux](SELinux.md) and [Audit framework](Audit_framework.md) enabled.

## Configuration

The default configuration file at `/etc/aide.conf` has defaults based on Fedora and is heavily commented. If you want to change the rules, see [aide.conf(5)](https://linux.die.net/man/5/aide.conf) and the [AIDE Manual](https://aide.github.io/doc/) for further documentation.

## Usage

To check your configuration, use `aide -D`.

To initialize the database, use `aide -i` or `aideinit`. Depending on your configuration and system, this command can take a while to complete.

You can check the system against the baseline database using `aide -C`, or update the baseline db using `aide -u`.

For more info, see [aide(1)](https://linux.die.net/man/1/aide).

### Cron

> **This article or section is out of date.** **Reason:** The package [added](https://aur.archlinux.org/cgit/aur.git/commit/?h=aide&id=b86c090111a2906f1be3eea255eb25805e1261a6) a service and .timer. See the post-install message how to activate them and check the journal for aide results. (Discuss in [Talk:AIDE](https://wiki.archlinux.org/title/Talk:AIDE))

AIDE can be run manually if desired, but you may want to run it automatically instead. How you set this up will depend on your [cron](Cron.md) daemon and MUA (if email notification is desired).

If cron is set up to automatically mail all job output, it can be as simple as

`#!/bin/bash -e`
```
# these should be the same as what's defined in /etc/aide.conf
database=/var/lib/aide/aide.db.gz
database_out=/var/lib/aide/aide.db.new.gz

if [ ! -f "$database" ]; then
        echo "$database not found" >&2
        exit 1
fi

aide -u || true

mv $database $database.back
mv $database_out $database
```

For examples of more complicated cron scripts see [\[2\]](https://gitweb.gentoo.org/repo/gentoo.git/plain/app-forensics/aide/files/aide.cron?id=ccc24f53ceaf513843796f263ac114bce32ff79b) or [\[3\]](https://rfxn.com/downloads/cron.aide).

### Security

Since the database is stored on the root filesystem, attackers can easily modify it to cover their tracks if they compromise your system. You may want to copy the database to offline, read-only media and perform checks against this copy periodically.

## See also

- [AIDE manual](https://aide.github.io/doc/)
- [Gentoo:Security Handbook/Intrusion detection](https://wiki.gentoo.org/wiki/Security_Handbook/Intrusion_detection)
- [Samhain Labs - file integrity checkers](https://www.la-samhna.de/library/scanners.html)
