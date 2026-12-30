---
title: "Oracle Database client"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Oracle_Database_client"
license: "GFDL-1.3-or-later"
categories: ["Database management systems", "Oracle"]
revision: 844898
updated: "2025-08-21"
---

# Oracle Database client

This document will explain how to install the Oracle database client under Arch Linux. The client is used to connect to Oracle databases running on other machines.

## Installation

Due to the way Oracle provides downloads of their software, the files cannot be retrieved automatically. You must download the necessary *.zip* files manually and place them in the same directory as the PKGBUILD from AUR, before running `makepkg`. You will need an Oracle account before you can log in and download the *.zip* files.

### Relevant packages

The packages to be [installed](Help/Reading.md#installation-of-packages) from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) are:

- [oracle-instantclient-basic](https://aur.archlinux.org/packages/oracle-instantclient-basic/) (AUR) - core Oracle client, required by all the other packages and any precompiled binaries using the native Oracle API
- [oracle-instantclient-sdk](https://aur.archlinux.org/packages/oracle-instantclient-sdk/) (AUR) - C header files, required to compile software that accesses Oracle using the native API
- [oracle-instantclient-sqlplus](https://aur.archlinux.org/packages/oracle-instantclient-sqlplus/) (AUR) - SQL\*Plus command line utility
- [oracle-instantclient-odbc](https://aur.archlinux.org/packages/oracle-instantclient-odbc/) (AUR) - UnixODBC connectivity
- [oracle-instantclient-jdbc](https://aur.archlinux.org/packages/oracle-instantclient-jdbc/) (AUR) - Java connectivity
- [oracle-instantclient-tools](https://aur.archlinux.org/packages/oracle-instantclient-tools/) (AUR) - Data Pump, SQL\*Loader and Workload Replay Client

### Installation paths

When using the packages in the AUR, the TNSNAMES file should be saved as `/etc/tnsnames.ora`. `ORACLE_HOME` should be set automatically to `/usr` in any new shells opened after the install, courtesy of `/etc/profile.d/oracle.sh`.

## gqlplus

After installing sqlplus, you might also want to install [gqlplus](https://aur.archlinux.org/packages/gqlplus/) (AUR), a frontend to sqlplus that adds command history and tab completion.
