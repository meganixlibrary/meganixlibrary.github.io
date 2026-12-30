---
title: "OpenDJ"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenDJ"
license: "GFDL-1.3-or-later"
categories: ["Directory services"]
revision: 812309
updated: "2024-07-12"
---

# OpenDJ

**Related articles**

- [LDAP Authentication](LDAP_authentication.md)
- [LDAP Hosts](LDAP_Hosts.md)
- [OpenLDAP](OpenLDAP.md)

[OpenDJ](https://www.openidentityplatform.org/opendj) is an LDAPv3 compliant open source [directory service](Category/Directory_services.md), which has been developed for the Java platform, providing a high performance, highly available, and secure store for managing identities.

It is an alternative to [OpenLDAP](OpenLDAP.md).

## Installation

[opendj](https://aur.archlinux.org/packages/opendj/) (AUR) package contains LDAP server and many LDAP related utilities such as `ldapsearch` which is also provided by [OpenLDAP](OpenLDAP.md).

> **Note:** Tools from [opendj](https://aur.archlinux.org/packages/opendj/) (AUR) are prefixed with `opendj-` to avoid causing conflicts.

## Configuration

> **This article or section needs expansion.** **Reason:** TODO (Discuss in [Talk:OpenDJ](https://wiki.archlinux.org/title/Talk:OpenDJ))

You can [start/enable](Help/Reading.md#control-of-systemd-units) `opendj.service`.

## Upgrade

After installing newer [opendj](https://aur.archlinux.org/packages/opendj/) (AUR) version, you will need to upgrade its database by executing:

```
# /usr/share/opendj/upgrade
```

## Troubleshooting

OpenDJ server log files are located in `/var/lib/opendj/logs/`.

Specifically take a look at `server.out` and `errors` files.

You can also check the [unit status](Help/Reading.md#control-of-systemd-units) of `opendj.service`.

## Tips

You can use Control Panel for some configuration:

```
# OPENDJ_JAVA_ARGS="-Xmx2048m" opendj-control-panel
```

## See also

- [Official OpenDJ Documentation](https://github.com/OpenIdentityPlatform/OpenDJ/wiki/Documentation)
- [LDAP authentication](LDAP_authentication.md)
- [OpenLDAP](OpenLDAP.md)
