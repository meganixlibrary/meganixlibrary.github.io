---
title: "Quassel"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Quassel"
license: "GFDL-1.3-or-later"
categories: ["Internet Relay Chat"]
revision: 858314
updated: "2025-12-21"
---

# Quassel

[Quassel](https://quassel-irc.org/) (sometimes referred to as Quassel IRC) is a cross-platform IRC client introduced in 2008. It is dual-licensed under GPLv2 and GPLv3, while most graphical data is licensed under the LGPL and provided by the [Oxygen Team](http://www.oxygen-icons.org/). The Quassel client uses the Qt framework for its user interface.

Quassel is split up into two parts by a server-client model; a client and a core. There is also a monolithic version of the official client that does not require a core. The core(server) is the application that actually does the communication with IRC networks, while the client(s) only communicates with the core. This gives the user a flexibility of having the same instance to IRC networks on different clients (e.g. [mobile](https://bugs.quassel-irc.org/projects/quassel-irc/wiki/Clients#Mobile-amp-Chat-you-can-chat-from-them), desktop) at the same time.

## Installation

### Basic usage

Just install the [quassel-monolithic](https://archlinux.org/packages/?name=quassel-monolithic) (or [quassel-monolithic-qt](https://archlinux.org/packages/?name=quassel-monolithic-qt) if you are not on KDE or you want to install fewer dependencies) package if you only want to use Quassel from a single computer (e.g. for quickly [asking for support](General_troubleshooting.md#additional-support) on [Arch IRC channels](https://wiki.archlinux.org/title/Arch_IRC_channels)).

## Configuration

### Setting up a bouncer (Quassel core) to be permanently online

Install [quassel-core](https://archlinux.org/packages/?name=quassel-core) on the server and [quassel-client](https://archlinux.org/packages/?name=quassel-client) (or [quassel-client-qt](https://archlinux.org/packages/?name=quassel-client-qt)) on your desktop.

[Obtain a TLS certificate](Transport_Layer_Security.md#obtaining-a-certificate). Concatenate both the private key and the certificate into `/var/lib/quassel/quasselCert.pem`:

```
# cat private_key.pem certificate.pem > /var/lib/quassel/quasselCert.pem
# chown quassel:quassel /var/lib/quassel/quasselCert.pem
```

Open TCP port `4242` in your [firewall](Category/Firewalls.md).

Start core by [starting](Help/Reading.md#control-of-systemd-units) `quassel.service`.

Start the client and connect to core:

```
$ quasselclient
```

Accept your self-created certificate.

Now set up your IRC-servers and IRC-nicknames on the core.

> **Note:** As this is the first time you connected to the core, you should see a wizard where you can set up the first user-account. If you do not get this wizard, your settings might be messed up, deleting `~/.config/quassel-irc.org/quassel-storage.sqlite` will allow the wizard to run but will require you to re-create your configuration.

If you choose to use [PostgreSQL](PostgreSQL.md) as backend you will need to create a database and user for quasselcore.

```
[postgres]$ psql -c "CREATE USER quassel WITH PASSWORD 'myPassword';"
[postgres]$ psql -c "CREATE DATABASE quassel WITH OWNER quassel ENCODING 'UTF8';"
```

See also [PostgreSQL instruction on Quassel wiki](https://bugs.quassel-irc.org/projects/quassel-irc/wiki/PostgreSQL).

Once it all works, you can [enable](Help/Reading.md#control-of-systemd-units) `quassel.service` to start automatically on system boot.

### Setting up multiple clients to connect through the same core

If you want additional users to be able to use the same core, run as the quassel user:

```
[quassel]$ quasselcore --configdir=/var/lib/quassel --add-user
```

It will then prompt you for a new account's username and password.

## Spell checking

For spell checking, make sure [hunspell](Language_checking.md#spell-checkers) and a language dictionary for it are installed. Enable it by selecting the check-boxes in *Settings > Configure Quassel... > Spell Checking* and restarting your client.

## Tips and tricks

### Viewing logs

In addition to the tools listed in the [Quassel wiki](https://bugs.quassel-irc.org/projects/quassel-irc/wiki/Quassel_Logging), [quarg](https://aur.archlinux.org/packages/quarg/) (AUR) allows searching through the database.

### Waiting until the network is up to start

By default, `quassel.service` is only depending on `network.target`. To wait until the network is up, [edit](Systemd.md#editing-provided-units) the unit to use [network-online.target](Systemd.md#running-services-after-the-network-is-up) instead:

`/etc/systemd/system/quassel.service.d/network-online.conf`
```
[Unit]
After=
After=network-online.target nss-lookup.target postgresql.service
Wants=
Wants=network-online.target postgresql.service
```

## See also

- [QuasselWiki](https://bugs.quassel-irc.org/projects/quassel-irc/wiki)
