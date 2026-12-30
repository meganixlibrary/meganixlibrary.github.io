---
title: "SpamAssassin"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SpamAssassin"
license: "GFDL-1.3-or-later"
categories: ["Mail server"]
revision: 883026
updated: "2026-08-09"
---

# SpamAssassin

**Related articles**

- [Postfix#SpamAssassin](Postfix.md#spamassassin)

[SpamAssassin](https://spamassassin.apache.org/) is a mail filter to identify spam.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [spamassassin](https://archlinux.org/packages/?name=spamassassin) package.

Create a sa-update-keys directory in `/etc/mail/spamassassin` and change the owner and group:

```
# mkdir -p /etc/mail/spamassassin/sa-update-keys /etc/mail/sa-update-keys
# chown -R spamd:spamd /etc/mail/spamassassin /etc/mail/sa-update-keys
# chmod 755 /etc/mail/spamassassin
# chmod 700 /etc/mail/spamassassin/sa-update-keys
```

Next [start/enable](Help/Reading.md#control-of-systemd-units) `spamassassin.service`.

## Usage

Go over `/etc/mail/spamassassin/local.cf` and configure it to your needs.

### Updating rules

To periodically update and compile the SpamAssassin matching patterns using [sa-update(1p)](https://man.archlinux.org/man/sa-update.1p) and [sa-compile(1p)](https://man.archlinux.org/man/sa-compile.1p), [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `spamassassin-update.timer`.

## Set maximum size for scanning

The default maximum size for scanning is 500 KB (see [spamc(1p)](https://man.archlinux.org/man/spamc.1p)). You can modify it: create the spamc configuration file. For example :

`/etc/mail/spamassassin/spamc.conf`
```
# spamc global configuration file

# max message size for scanning = 1Mo
-s 1000000
```

## Using a SQL database

SpamAssassin can load user preferences, Bayesian filter data and auto-whitelist from a SQL database. This is specially helpful for a virtual user mail setup, where users do not have a `$HOME/.spamassassin` directory with their SpamAssassin data.

> **Note:** Since [TxRep plugin](https://cwiki.apache.org/confluence/display/SPAMASSASSIN/TxRep) is a newer and enhanced replacement for [Auto-Welcomelist](https://cwiki.apache.org/confluence/display/SPAMASSASSIN/AutoWelcomelist) and [Auto-Whitelist](https://cwiki.apache.org/confluence/display/spamassassin/AutoWhitelist), this is the covered implementation in this article

### MySQL

Install [perl-dbd-mysql](https://archlinux.org/packages/?name=perl-dbd-mysql). Then, create the database:

`$ mysql -u root -p`
```
CREATE DATABASE <db_name>;
GRANT ALL ON <db_name>.* TO '<db_user>'@'localhost' IDENTIFIED BY '<password>';
```

Git-clone [SpamAssassin's source](https://github.com/apache/spamassassin). Under the `sql/` directory you will find the required files to create the database tables. Note that `TYPE` has been replaced by `ENGINE` in recent MySQL versions, so replace it accordingly in the used `.sql` files if needed.

Create the tables for user preferences, Bayesian filter data and TxRep, respectively:

```
$ mysql -u root -p <db_name> < userpref_mysql.sql
$ mysql -u root -p <db_name> < bayes_mysql.sql
$ mysql -u root -p <db_name> < txrep_mysql.sql
```

TxRep is optional, so skip it if you're not using it. In case you want to use it but haven't configured it yet, please refer to [Mail::SpamAssassin::Plugin::TxRep(3)](https://man.archlinux.org/man/Mail%3A%3ASpamAssassin%3A%3APlugin%3A%3ATxRep.3)

Make sure to have the following your configuration file:

`/etc/mail/spamassassin/local.cf`
```
## MySQL database setup
# User scores
user_scores_dsn             DBI:mysql:<db_name>:localhost
user_scores_sql_username    <db_user>
user_scores_sql_password    <password>

# Bayesian filter
bayes_store_module          Mail::SpamAssassin::BayesStore::MySQL
bayes_sql_dsn               DBI:mysql:<db_name>:localhost
bayes_sql_username          <db_user>
bayes_sql_password          <password>

# TxRep plugin
txrep_factory               Mail::SpamAssassin::SQLBasedAddrList
user_awl_dsn                DBI:mysql:<db_name>:localhost
user_awl_sql_username       <db_user>
user_awl_sql_password       <password>
```

Finally, [restart](Help/Reading.md#control-of-systemd-units) `spamassassin.service`.

## Plugins

### ClamAV

Install and setup clamd as described in [ClamAV](ClamAV.md).

Follow one of the above instructions to call SpamAssassin from within your mail system.

[Install](Help/Reading.md#installation-of-packages) the [perl-cpanplus-dist-arch](https://aur.archlinux.org/packages/perl-cpanplus-dist-arch/) (AUR) package. Then install the ClamAV perl library as follows:

```
# /usr/bin/vendor_perl/cpanp -i File::Scan::ClamAV
```

Add the 2 files from <https://wiki.apache.org/spamassassin/ClamAVPlugin> into `/etc/mail/spamassassin/`. Edit `/etc/mail/spamassassin/clamav.pm` and update `$CLAMD_SOCK` to point to your Clamd socket location (default is `/run/clamav/clamd.ctl`).

Finally, [restart](Help/Reading.md#control-of-systemd-units) `spamassassin.service`.

### Razor

> **Note:** Razor is now actively maintained by Todd Rinaldo.[\[1\]](https://github.com/cpan-authors/Razor2-Client-Agent/)

[Vipul's Razor](https://razor.sourceforge.net/) is a distributed, collaborative, spam detection and filtering network.

Make sure you have installed SpamAssassin first, then:

[Install](Help/Reading.md#installation-of-packages) the [razor](https://archlinux.org/packages/?name=razor) package.

Register with Razor.

```
# mkdir /etc/mail/spamassassin/razor
# chown spamd:spamd /etc/mail/spamassassin/razor
[spamd]$ cd /etc/mail/spamassassin/razor
[spamd]$ /usr/bin/vendor_perl/razor-admin -home=/etc/mail/spamassassin/razor -register
[spamd]$ /usr/bin/vendor_perl/razor-admin -home=/etc/mail/spamassassin/razor -create
[spamd]$ /usr/bin/vendor_perl/razor-admin -home=/etc/mail/spamassassin/razor -discover
```

To tell SpamAssassin about Razor, add the following line to `/etc/mail/spamassassin/local.cf`:

```
razor_config /etc/mail/spamassassin/razor/razor-agent.conf
```

To tell Razor about itself, add the following line to `/etc/mail/spamassassin/razor/razor-agent.conf`:

```
razorhome = /etc/mail/spamassassin/razor/
```

Finally, [restart](Help/Reading.md#control-of-systemd-units) `spamassassin.service`.

## Tips and tricks

### Maintaining TxRep SQL table

It is recommended to keep TxRep SQL table clear of stale data, for performance and storage reasons. Here is a sample query that can be run on a regular schedule:

```
DELETE FROM txrep WHERE last_hit <= (now() - INTERVAL 120 day);
```
