---
title: "Iscsi-util-bin"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Iscsi-util-bin"
license: "GFDL-1.3-or-later"
categories: ["Network sharing", "System administration"]
revision: 885471
updated: "2026-09-11"
---

# Iscsi-util-bin

> **This article or section is a candidate for merging with [Open-iSCSI](Open-iSCSI.md).** **Notes:** Mostly the projects README, there is very little actually unique information in here (Discuss in [Talk:Iscsi-util-bin](https://wiki.archlinux.org/title/Talk:Iscsi-util-bin))

## Introduction

**iscsi-util-bin** is a graphical user interface (GUI) for managing iSCSI sessions on Linux. It is built with the cross‑platform **Avalonia** framework and provides a simple alternative to using `iscsiadm` directly. The project offers a portable AppImage as well as an AUR package.

## Features

- Target discovery.
- Session management (login/logout).
- CHAP authentication support.
- Session parameter configuration.
- Cross‑platform Avalonia-based interface.
- Portable AppImage with no external dependencies.
- Integration with [open-iscsi](https://archlinux.org/packages/?name=open-iscsi).

## Installation

### From AUR

Install [iscsi-util-bin](https://aur.archlinux.org/packages/iscsi-util-bin/) (AUR).

### AppImage

The AppImage can be downloaded from the project’s release page:

- <https://github.com/mijocecr/iscsi-util/releases>

Make it executable:

`bash`
```
chmod +x iscsi-util.appimage
./iscsi-util.appimage
```

## Dependencies

- [open-iscsi](https://archlinux.org/packages/?name=open-iscsi) — required for iSCSI discovery, login, logout and session management.
- [dotnet-runtime-9.0](https://archlinux.org/packages/?name=dotnet-runtime-9.0) — required when running the non‑AppImage packaged version.
- [util-linux](https://archlinux.org/packages/?name=util-linux) — provides lsblk, blkid, mount, umount and other essential tools.
- [libnotify](https://archlinux.org/packages/?name=libnotify) — required for desktop notifications.
- [e2fsprogs](https://archlinux.org/packages/?name=e2fsprogs) — ext2/3/4 filesystem support.
- [xfsprogs](https://archlinux.org/packages/?name=xfsprogs) — XFS filesystem support.
- [btrfs-progs](https://archlinux.org/packages/?name=btrfs-progs) — Btrfs filesystem support.
- [f2fs-tools](https://archlinux.org/packages/?name=f2fs-tools) — F2FS filesystem support.
- [ntfs-3g](https://archlinux.org/packages/?name=ntfs-3g) — NTFS filesystem support.
- [exfatprogs](https://archlinux.org/packages/?name=exfatprogs) — exFAT filesystem support.

## Usage

When launched, the application automatically detects existing configuration under `/etc/iscsi`. The main operations include:

- Discovering targets:

`bash`
```
iscsiadm -m discovery -t sendtargets -p <IP>
```

- Logging in to a target.
- Logging out.
- Configuring CHAP authentication.
- Viewing active sessions.

The application acts as a visual layer on top of these operations.

## System integration

iscsi-util can configure iSCSI nodes so that they are automatically logged in at boot using the standard [open-iscsi](https://archlinux.org/packages/?name=open-iscsi) mechanisms. For details on how automatic login works, see:

- [iSCSI](ISCSI.md)
- [Open-iSCSI#Automatic_login](Open-iSCSI.md)

## Troubleshooting

- Ensure the `iscsid` service is running:

`bash`
```
systemctl status iscsid
```

- Verify network connectivity to the target.
- Check logs:

`bash`
```
journalctl -u iscsid
```

## External links

- [Github repository](https://github.com/mijocecr/iscsi-util)
- [AUR package](https://aur.archlinux.org/packages/iscsi-util-bin)
