---
title: "Sendmail"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sendmail"
license: "GFDL-1.3-or-later"
categories: ["Mail server"]
revision: 844153
updated: "2025-08-16"
---

# Sendmail

**Related articles**

- [Mail server](Mail_server.md)

[Sendmail](https://en.wikipedia.org/wiki/Sendmail) is the classic [mail transfer agent](Mail_server.md) from the Unix world. This article builds upon [Mail server](Mail_server.md).

The goal of this article is to setup Sendmail for local user accounts, without using MySQL or other databases, and also allowing the creation of *mail-only accounts*.

## Installation

> **The factual accuracy of this article or section is disputed.** **Reason:** sendmail can be used with other MDAs than procmail. (Discuss in [Talk:Sendmail#MDA_compatibility](https://wiki.archlinux.org/title/Talk:Sendmail#MDA_compatibility))

[Install](Help/Reading.md#installation-of-packages) the [sendmail](https://aur.archlinux.org/packages/sendmail/) (AUR), [procmail](https://aur.archlinux.org/packages/procmail/) (AUR) and [m4](https://archlinux.org/packages/?name=m4) packages.

## Adding users

Create a [Linux user](Users_and_groups.md) for each user that wants to receive email at *username@your-domain.com*. To add *mail-only accounts*, that is, users who can get email, but cannot have shell access or login on X, you can add them like this:

```
# useradd -m -s /usr/bin/nologin username
```

## Configuration

### Obtain TLS certificate

> **Warning:** If you deploy [TLS](https://en.wikipedia.org/wiki/TLS), be sure to follow [weakdh.org's guide](https://weakdh.org/sysadmin.html) and [disable SSLv3](https://disablessl3.com/) to prevent vulnerabilities. For more information see [Server-side TLS](Transport_Layer_Security.md#server-side-recommendations).

To obtain a certificate, see [OpenSSL#Usage](OpenSSL.md#usage).

### sendmail.cf

> **The factual accuracy of this article or section is disputed.** **Reason:** Are those quotes correct and those end-of-line `dnl` statements necessary? (Discuss in [Talk:Sendmail](https://wiki.archlinux.org/title/Talk:Sendmail))

Create the file `/etc/mail/sendmail.mc`. You can read all the options for configuring sendmail on the file `/usr/share/sendmail-cf/README`.

> **Warning:** If you create your own sendmail.mc file, remember that plaintext auth over **non-TLS** is very risky. Using the following example forces TLS and is therefore more safe unless you know what are you doing

Here is an example using auth over [TLS](https://en.wikipedia.org/wiki/Transport_Layer_Security). The example has comments explaing how it works. The comments start with `dnl` .

`/etc/mail/sendmail.mc`
```
include(`/usr/share/sendmail-cf/m4/cf.m4')
define(`confDOMAIN_NAME', `your-domain.com')dnl
FEATURE(use_cw_file)
dnl  The following allows relaying if the user authenticates,
dnl  and disallows plaintext authentication (PLAIN/LOGIN) on
dnl  non-TLS links:
define(`confAUTH_OPTIONS', `A p y')dnl
dnl
dnl  Accept PLAIN and LOGIN authentications:
TRUST_AUTH_MECH(`LOGIN PLAIN')dnl
define(`confAUTH_MECHANISMS', `LOGIN PLAIN')dnl
dnl
dnl Make sure this paths correctly point to your SSL cert files:
define(`confCACERT_PATH',`/etc/ssl/certs')
define(`confCACERT',`/etc/ssl/cacert.pem')
define(`confSERVER_CERT',`/etc/ssl/certs/server.crt')
define(`confSERVER_KEY',`/etc/ssl/private/server.key')
dnl
FEATURE(`virtusertable', `hash /etc/mail/virtusertable.db')dnl
OSTYPE(linux)dnl
MAILER(local)dnl
MAILER(smtp)dnl
```

Then process it with

```
# m4 /etc/mail/sendmail.mc > /etc/mail/sendmail.cf
```

### local-host-names

Put your domains on the `local-host-names` file:

`/etc/mail/local-host-names`
```
localhost
your-domain.com
mail.your-domain.com
localhost.localdomain
```

Make sure the domains are also resolved by your `/etc/hosts` file.

### access.db

Create the file `/etc/mail/access` and put there the base addresses where you want to be able to relay mail. Lets suppose you have a vpn on `10.5.0.0/24`, and you want to relay mails from any ip in that range:

`/etc/mail/access`
```
10.5.0 RELAY
127.0.0 RELAY
```

Then process it with

```
# makemap hash /etc/mail/access.db < /etc/mail/access
```

### aliases.db

Edit the file `/etc/mail/aliases` and uncomment the line `#root:         human being here` and change it to be like this:

`/etc/mail/aliases`
```
root:         your-username
```

You can add aliases for your usernames there, like:

`/etc/mail/aliases`
```
coolguy:      your-username
somedude:     your-username
```

Then process it with

```
# newaliases
```

### virtusertable.db

Create your `virtusertable` file and put there aliases that includes domains (useful if your server is hosting several domains)

`/etc/mail/virtusertable`
```
your-username@your-domain.com         your-username
joe@my-other.tld                      joenobody
```

Then process it with

```
# makemap hash /etc/mail/virtusertable.db < /etc/mail/virtusertable
```

### Start on boot

[Enable/start](Help/Reading.md#control-of-systemd-units) the following units.

- `saslauthd.service`
- `sendmail.service`
- `sm-client.service`

### SASL authentication

Add a user to the SASL database for SMTP authentication.

```
# saslpasswd2 -c your-username
```

## Tips and tricks

### Forward all the mail of one domain to certain user

To forward all mail addressed to any user in the **my-other.tld** domain to **your-username@your-domain.com**:

`/etc/mail/virtusertable`
```
@my-other.tld        your-username@your-domain.com
```

Do not forget to process it again with

```
# makemap hash /etc/mail/virtusertable.db < /etc/mail/virtusertable
```
