---
title: "aerc"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Aerc"
license: "GFDL-1.3-or-later"
categories: ["Email clients", "Console applications"]
revision: 881569
updated: "2026-07-16"
---

# aerc

[aerc](https://aerc-mail.org/) is a terminal-based e-mail client with [Vim](Vim.md)-style keybindings and an ex-command system. It uses an embedded teminal which allows to use any terminal-editor as an embedded component to compose e-mails. *aerc* comes with inbuilt support for IMAP and SMTP, but also supports Maildir and [Notmuch](Notmuch.md). While *aerc* provides a simple wizard to set up an e-mail account, the complete configuration is handled in text files within `$XDG_CONFIG_HOME/aerc`.

*aerc* is written in [Go](Go.md) and uses the [Tcell](https://github.com/gdamore/tcell) package for the terminal UI.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [aerc](https://archlinux.org/packages/?name=aerc) package.

## Tips and tricks

### Khard as addressbook provider

[khard](https://archlinux.org/packages/?name=khard) can be configured as an address book provider[\[1\]](https://web.archive.org/web/20240228090904/https://ewintr.nl/devnotes/2020/address-book-in-aerc-with-khard/):

`$XDG_CONFIG_HOME/aerc/aerc.conf`
```
[compose]
address-book-cmd=khard email --parsable --remove-first-line %s
```

### Send from an alias

In the section corresponding to the account having multiple email addresses (at least one alias) of the `accounts.conf` file (refer to [aerc-accounts(5)](https://man.archlinux.org/man/aerc-accounts.5)), add the following line:

`$XDG_CONFIG_HOME/aerc/accounts.conf`
```
use-envelope-from = true
```

This will read the `from` address from the header to choose the alias to use.

### Display Notmuch tags

When using [Notmuch](Notmuch.md) as a backend in the `accounts.conf` file (refer to [aerc-notmuch(5)](https://man.archlinux.org/man/aerc-notmuch.5)), one may display the Notmuch's tags inside the mail list by adding the following inside the `aerc.conf` [\[2\]](https://lists.sr.ht/~rjarry/aerc-discuss/%3CD74TRLOLNC1E.98VZHB938D7@etriadi.com%3E#%3CD74U9GZ865N8.1GSR1W8LVIVMS@jasoncarloscox.com%3E):

`$XDG_CONFIG_HOME/aerc/aerc.conf`
```
[ui]
index-columns=date<=,name<20,flags>=,subject<*,notmuch>=
column-notmuch= \
{{- (map .Labels \
        (exclude .Folder) \
        (exclude "replied|passed|attachment|flagged|unread|draft") \
        | join ",") -}}
```

### Save sent mails

If you want to save every sent mail in a specific directory in your mailbox, put the following line into `accounts.conf`.

To save every mail in a mail box named "SENT":

`$XDG_CONFIG_HOME/aerc/accounts.conf`
```
copy-to = SENT
```

## See also

### Officials

- [The official aerc website](https://aerc-mail.org/)
- [The aerc repository](https://git.sr.ht/~rjarry/aerc)
- [The aerc Wiki](https://man.sr.ht/~rjarry/aerc)
- [The aerc mailing lists](https://sr.ht/~rjarry/aerc/lists)

### Third-party posts

- [Email client (aerc) - Will Webberley](https://wilw.dev/notes/aerc)
