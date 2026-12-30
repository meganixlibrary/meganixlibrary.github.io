---
title: "SQLite"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SQLite"
license: "GFDL-1.3-or-later"
aliases: ["LASP", "Sqlite", "Sqlite3"]
categories: ["Relational DBMSs"]
revision: 881100
updated: "2026-07-09"
---

# SQLite

From the [project home page](https://www.sqlite.org/):

SQLite is a software library that implements a self-contained, serverless, zero-configuration, transactional SQL database engine. SQLite is the most widely deployed SQL database engine in the world. The source code for SQLite is in the public domain.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [sqlite](https://archlinux.org/packages/?name=sqlite) package.

Related packages are:

- [sqlite-doc](https://archlinux.org/packages/?name=sqlite-doc) – most of the static HTML files that comprise this website, including all of the SQL Syntax and the C/C++ interface specs and other miscellaneous documentation [\[1\]](https://www.sqlite.org/docs.html)
- [sqlite-analyzer](https://archlinux.org/packages/?name=sqlite-analyzer) – `sqlite3_analyzer` is a command-line utility program that measures and displays how much and how efficiently space is used by individual tables and indexes with an SQLite database file [\[2\]](https://www.sqlite.org/sqlanalyze.html)
- [sqlite-tcl](https://archlinux.org/packages/?name=sqlite-tcl) – the Tcl interface to the SQLite library [\[3\]](https://www.sqlite.org/tclsqlite.html)
- [php-sqlite](https://archlinux.org/packages/?name=php-sqlite) – sqlite3 module for PHP (do not forget to enable it in `/etc/php/php.ini`)
- [ruby-sqlite3](https://archlinux.org/packages/?name=ruby-sqlite3) – Ruby bindings for the SQLite3 embedded database
- [gambas3-gb-db-sqlite3](https://archlinux.org/packages/?name=gambas3-gb-db-sqlite3) – Gambas3 Sqlite3 database access component

## Using sqlite3 command line shell

The SQLite library includes a simple command-line utility named sqlite3 that allows the user to manually enter and execute SQL commands against an SQLite database.

### Create a database

```
$ sqlite3 databasename
```

### Create table

```
sqlite> create table tblone(one varchar(10), two smallint);
```

### Insert data

```
sqlite> insert into tblone values('helloworld',20);
sqlite> insert into tblone values('archlinux', 30);
```

### Search database

`sqlite> select * from tblone;`
```
helloworld|20
archlinux|30
```

See the [sqlite docs](https://www.sqlite.org/docs.html).

## Software

- **Bobby** — Lets you open SQLite database files (.db, .sqlite) and browse the tables inside.
  <https://apps.gnome.org/Bobby/> || [bobby](https://aur.archlinux.org/packages/bobby/) (AUR)

- **DB Browser for SQLite** — High quality, visual, open source tool to create, design, and edit database files compatible with SQLite.
  <https://sqlitebrowser.org/> || [sqlitebrowser](https://archlinux.org/packages/?name=sqlitebrowser)

- **Sqliteman** — Simple sqlite3 browser and editor.
  <https://sqliteman.dev> || [sqliteman](https://aur.archlinux.org/packages/sqliteman/) (AUR)

- **litecli** — A command line interface for SQLite with auto-completion and syntax highlighting.
  <https://litecli.com/> || [litecli](https://aur.archlinux.org/packages/litecli/) (AUR)

For tools supporting multiple DBMSs, see [List of applications/Documents#Database tools](List_of_applications/Documents/office.md#database-tools).

## Using sqlite in shell script

See forum [post](https://bbs.archlinux.org/viewtopic.php?id=109802).

## See also

- [SQLite homepage](https://www.sqlite.org)
- [SQLite Hammer](https://web.archive.org/web/20160429004604/http://hubpages.com/technology/sqlitehammer)
- [Using SQLite - Oreilly Book](https://www.oreilly.com/library/view/using-sqlite/9781449394592)
- [SQLite - Apress Book](https://www.amazon.com/Definitive-Guide-SQLite-Mike-Owens/dp/1590596730)
