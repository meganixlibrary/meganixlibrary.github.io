---
title: "MySQL"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MySQL"
license: "GFDL-1.3-or-later"
aliases: ["InnoDB"]
categories: ["Relational DBMSs", "Oracle"]
revision: 862682
updated: "2026-01-25"
---

# MySQL

[MySQL](https://en.wikipedia.org/wiki/MySQL) is a widely spread, multi-threaded, multi-user SQL database, developed by Oracle.

## Installation

Arch Linux favors [MariaDB](MariaDB.md), a community-developed fork of MySQL, aiming for drop-in compatibility.

Oracle's MySQL was [dropped](https://archlinux.org/news/mariadb-replaces-mysql-in-repositories/) to the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository): [mysql](https://aur.archlinux.org/packages/mysql/) (AUR).

Another fork aiming to be fully compatible is [Percona Server](https://en.wikipedia.org/wiki/Percona_Server_for_MySQL), available as [percona-server](https://archlinux.org/packages/?name=percona-server).

The [InnoDB](https://en.wikipedia.org/wiki/InnoDB) storage engine by Oracle was also forked by Percona as [XtraDB](https://en.wikipedia.org/wiki/XtraDB). The fork is used by both [MariaDB](MariaDB.md) and Percona Server.

### Graphical tools

- **[phpMyAdmin](PhpMyAdmin.md)** — MySQL web interface, written in PHP.
  <https://www.phpmyadmin.net> || [phpmyadmin](https://archlinux.org/packages/?name=phpmyadmin)

- **[MySQL Workbench](https://en.wikipedia.org/wiki/MySQL_Workbench)** — Unified visual tool for database architects, developers, and DBAs. Developed by Oracle and not guaranteed to work with [MariaDB](MariaDB.md).
  <https://www.mysql.com/products/workbench/> || [mysql-workbench](https://archlinux.org/packages/?name=mysql-workbench)

For tools supporting multiple DBMSs, see [List of applications/Documents#Database tools](List_of_applications/Documents/office.md#database-tools).

### Console tools

- **MyCLI** — A terminal client for MySQL with autocompletion and syntax highlighting.
  <https://www.mycli.net> || [mycli](https://aur.archlinux.org/packages/mycli/) (AUR)

### Programmatic access

- [JDBC and MySQL](JDBC_and_MySQL.md)
- [PHP#MySQL/MariaDB](PHP.md#mysqlmariadb)
- [Python](Python.md)
  - [python-mysqlclient](https://archlinux.org/packages/?name=python-mysqlclient)
  - [python-mysql-connector](https://archlinux.org/packages/?name=python-mysql-connector)
- [C++](C.md)
  - [mysql++](https://archlinux.org/packages/?name=mysql%2B%2B)
- [Perl](Perl.md)
  - [perl-dbd-mysql](https://archlinux.org/packages/?name=perl-dbd-mysql)
- [Ruby](Ruby.md)
  - [ruby-mysql2](https://aur.archlinux.org/packages/ruby-mysql2/) (AUR)

### Docker

A docker image is available: <https://hub.docker.com/_/mysql>

## Troubleshooting

### Cannot connect to local MySQL server through socket

If running a new container fails to start, you may need to increase the [ulimit](https://docs.docker.com/engine/reference/commandline/run/#ulimit). See [GitHub issue](https://github.com/docker-library/mysql/issues/579) for more information.
