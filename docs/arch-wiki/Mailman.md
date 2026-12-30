---
title: "Mailman"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mailman"
license: "GFDL-1.3-or-later"
categories: ["Mail server"]
revision: 846300
updated: "2025-09-05"
---

# Mailman

[Mailman](https://gitlab.com/mailman/mailman) is a mailing list management system. It is used in conjunction with a [mail server](Mail_server.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [mailman3](https://archlinux.org/packages/?name=mailman3) package.

Mailman can be used in conjunction with [Postorius](Postorius.md) (for configuration) and [Hyperkitty](Hyperkitty.md) (for archiving).

> **Note:** *Mailman* runs as a dedicated `mailman` user, therefore any calls to the `mailman` executable have to be done as the `mailman` user.

## Configuration

> **The factual accuracy of this article or section is disputed.** **Reason:** Instructions below do not lead to functional deployments of mailman3 or any of its components. (Discuss in [Talk:Mailman#mailman3 Instructions broken](https://wiki.archlinux.org/title/Talk:Mailman#mailman3_Instructions_broken))

All configuration for Mailman takes place in `/etc/mailman.cfg`. The schema explaining all possible configuration options and setting the defaults is stored in `/usr/lib/python3.8/site-packages/mailman/config/schema.cfg`.

The configuration is also accessible via the command line. Run the following command as the `mailman` user (e.g. using [sudo](Sudo.md) or [su](Su.md)):

```
[mailman]$ mailman conf
```

### Database

Mailman by default uses an [SQLite](SQLite.md) [database](https://mailman.readthedocs.io/en/latest/src/mailman/docs/database.html) in `/var/lib/mailman/data/`, but can be configured to use [MariaDB](MariaDB.md) or [PostgreSQL](PostgreSQL.md).

#### SQLite

The default location for the [SQLite](SQLite.md) database is already reflected in the `schema.cfg` and therefore does not have to be set in Mailman's configuration.

`/etc/mailman.cfg`
```
[database]
url: sqlite:////var/lib/mailman/data/mailman.db
```

#### MariaDB

[Install](Help/Reading.md#installation-of-packages) the [python-pymysql](https://archlinux.org/packages/?name=python-pymysql) package and configure a database on [MariaDB](MariaDB.md).

`/etc/mailman.cfg`
```
[database]
class: mailman.database.mysql.MySQLDatabase
url: mysql+pymysql://myuser:mypassword@mymysqlhost/mailman?charset=utf8&use_unicode=1
```

#### PostgreSQL

[Install](Help/Reading.md#installation-of-packages) the [python-psycopg2](https://archlinux.org/packages/?name=python-psycopg2) package and create a database using [PostgreSQL](PostgreSQL.md).

`/etc/mailman.cfg`
```
[database]
class: mailman.database.postgresql.PostgreSQLDatabase
url: postgres://myuser:mypassword@mypghost/mailman
```

### REST API

Mailman exposes its REST API based on the settings in the `[webservice]` section of the configuration. Make sure to replace the default values for `admin_user` and `admin_pass` (do **not** use the example values below).

`/etc/mailman.cfg`
```
[webservice]
admin_user: my_new_admin_user_name
admin_pass: my_new_admin_user_password
```

### ARC

By default [DMARC](https://en.wikipedia.org/wiki/DMARC) and [DKIM](https://en.wikipedia.org/wiki/DKIM) are disabled. The configuration takes place in the `[ARC]` section of the configuration file. Make sure to set necessary values and read the documentation about the defaults.

`/etc/mailman.cfg`
```
[ARC]
enabled: yes
authserv_id: mailserver.tld
trusted_authserv_ids: subdomain.mailserver.tld, other.mailserver.tld
privkey: /path/to/privatekey.pem
selector: test
domain: mailserver.tld
```

### MTA

To connect a mail-transfer-agent (MTA), it is necessary to configure the `[mta]` section in the configuration file. [Upstream documentation](https://mailman.readthedocs.io/en/latest/src/mailman/docs/mta.html) covers examples for [postfix](Postfix.md), [exim](Exim.md) and [sendmail](Sendmail.md), but other MTAs are technically possible.

#### Postfix

To connect to a local [postfix](Postfix.md) instance the following configuration section can be used:

`/etc/mailman.cfg`
```
[mta]
incoming: mailman.mta.postfix.LMTP
outgoing: mailman.mta.deliver.deliver
lmtp_host: mail.example.com
lmtp_port: 8024
smtp_host: mail.example.com
smtp_port: 25
```

The [postfix](Postfix.md) configuration has to be extended to ensure compatibility (see [upstream notes](https://mailman.readthedocs.io/en/latest/src/mailman/docs/mta.html#basic-postfix-connections)).

`/etc/postfix/main.cf`
```
[..]
recipient_delimiter = +
unknown_local_recipient_reject_code = 550
owner_request_special = no
[..]
```

Additionally, [postfix](Postfix.md) needs to be made aware of mailman's [transport maps](https://mailman.readthedocs.io/en/latest/src/mailman/docs/mta.html#transport-maps). Depending on the postfix configuration these may look similar to the following.

> **Note:** The following examples assume that existing values for `transport_maps`, `local_recipient_maps`, `relay_domains`, `virtual_mailbox_domains` and `virtual_alias_maps` are merged with the additional values.

`/etc/postfix/main.cf`
```
[..]
transport_maps = hash:/var/lib/mailman/data/postfix_lmtp
local_recipient_maps = hash:/var/lib/mailman/data/postfix_lmtp
relay_domains = hash:/var/lib/mailman/data/postfix_domains
[..]
```

If `postmap` is not directly accessible by mailman for creating the default hash-based alias maps, it is possible to generate regular expression based alias maps instead. To overwrite the default Python-class based configuration, mailman allows the use of a configuration file. Create the following file:

`/etc/postfix-mailman.cfg`
```
[postfix]
postmap_command: /usr/bin/postmap
transport_file_type: regex
```

Add the file to the `[mta]` section in mailman's configuration file.

`/etc/mailman.cfg`
```
[mta]
[..]
configuration: /etc/postfix-mailman.cfg
```

Afterwards the `regexp` based exports can then be used in the [postfix](Postfix.md) configuration.

`/etc/postfix/main.cf`
```
[..]
transport_maps = regexp:/var/lib/mailman/data/postfix_lmtp
local_recipient_maps = regexp:/var/lib/mailman/data/postfix_lmtp
relay_domains = regexp:/var/lib/mailman/data/postfix_domains
[..]
```

> **Note:** Make sure to create the new alias maps after changing their type (e.g. from `hash` to `regexp`): `[mailman]$ mailman aliases`

To connect to a local [postfix](Postfix.md) instance with a [virtual mail](Postfix.md#virtual-mail) setup, first [set an alias domain](Postorius.md#set-an-alias-domain). Afterwards alter the respective configuration.

`/etc/postfix/main.cf`
```
[..]
local_recipient_maps = regexp:/var/lib/mailman/data/postfix_lmtp
transport_maps = regexp:/var/lib/mailman/data/postfix_lmtp
virtual_mailbox_domains = regexp:/var/lib/mailman/data/postfix_domains
virtual_alias_maps = regexp:/var/lib/mailman/data/postfix_vmap
[..]
```

## Running

[Enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) `mailman3.service`.

Several [systemd](Systemd.md) services with timers exist, taking care of various aspects of the list management:

- `mailman3-digests.timer`: for sending out daily digests to subscribers
- `mailman3-gatenews.timer`: for hourly polling of [NNTP](https://en.wikipedia.org/wiki/Network_News_Transfer_Protocol) servers for news
- `mailman3-notify.timer`: for sending out daily notifications to admins about pending requests

## Setup

### Integrate with a mail server

> **This article or section needs expansion.** **Reason:** Example for setup with [mail server](Mail_server.md) (based on [upstream documentation](https://mailman.readthedocs.io/en/latest/src/mailman/docs/mta.html)). (Discuss in [Talk:Mailman](https://wiki.archlinux.org/title/Talk:Mailman))

### Integrate with Hyperkitty

Mailman does not automatically archive mails on its own. The [Hyperkitty](Hyperkitty.md) web application is used for this purpose. Based on a plugin, mailman is able to send mails to a [Hyperkitty](Hyperkitty.md) instance for archival.

[Install](Help/Reading.md#installation-of-packages) the [mailman3-hyperkitty](https://archlinux.org/packages/?name=mailman3-hyperkitty) package and configure `/etc/mailman-hyperkitty.cfg`.

`/etc/mailman-hyperkitty.cfg`
```
[general]
base_url: https://example.tld/hyperkitty/
api_key: super_secret_password
```

Afterwards, make mailman aware of the plugin:

`/etc/mailman.cfg`
```
[archiver.hyperkitty]
class: mailman_hyperkitty.Archiver
enable: yes
configuration: /etc/mailman-hyperkitty.cfg
```

## Tips and tricks

### Migrate from mailman \< 3.0

Mailman offers the possibility of importing mailman \< 3.0 based list databases (`config.pck`). Run the following command as the `mailman` user (e.g. using [sudo](Sudo.md) or [su](Su.md)):

```
[mailman]$ mailman import21 LISTSPEC PICKLE_FILE
```

Here, `LISTSPEC` represents a fully-qualified name of a list to import (e.g. `list@example.com`) and `PICKLE_FILE` the path to the list's `config.pck` file.

> **Note:** The mailman2 list to be imported **must** already exist on the target mailman instance.

### REST API

Mailman exposes a [REST API](https://mailman.readthedocs.io/en/latest/src/mailman/rest/docs/rest.html#the-rest-server), which can be interfaced using custom tooling, based on [python-mailmanclient](https://archlinux.org/packages/?name=python-mailmanclient).

## See also

- [Mailman Documentation](https://mailman.readthedocs.io/en/latest/) - The upstream documentation
- [Mailmanclient Documentation](https://mailmanclient.readthedocs.io/en/latest/) - The upstream documentation
- [Connecting to Mailman](https://hyperkitty.readthedocs.io/en/latest/install.html#connecting-to-mailman) - The upstream documentation on [mailman3-hyperkitty](https://archlinux.org/packages/?name=mailman3-hyperkitty)
- [Mailman Suite Documentation](https://docs.mailman3.org/en/latest/) - The (high level) upstream documentation for the entire Mailman Suite (Mailman, Hyperkitty and Postorius)
