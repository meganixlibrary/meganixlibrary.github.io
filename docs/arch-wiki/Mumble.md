---
title: "Mumble"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mumble"
license: "GFDL-1.3-or-later"
categories: ["Voice over IP"]
revision: 847859
updated: "2025-10-02"
---

# Mumble

**Related articles**

- [Discord](Discord.md)
- [TeamSpeak](TeamSpeak.md)

From [Wikipedia, the free encyclopedia](https://en.wikipedia.org/wiki/Mumble_%28software%29):

Mumble is a voice over IP (VoIP) application primarily designed for use by gamers, similar to programs such as TeamSpeak and Ventrilo.

This page goes over installation and configuration of both the client portion of the software (Mumble) and the server portion (Murmur).

## Client

### Installation

[Install](Help/Reading.md#installation-of-packages) the [mumble](https://archlinux.org/packages/?name=mumble) package.

### Configuration

When you first launch the client, a configuration wizard will take you through the setup process. Settings can be changed later through the menu.

For a discussion of advanced settings, see the [official documentation](https://wiki.mumble.info/wiki/). The [Mumbleguide](https://wiki.mumble.info/wiki/Mumbleguide) is a good starting point.

## Server

The Mumble project maintains a good [guide](https://wiki.mumble.info/wiki/Murmurguide) for setting up the server. What follows is a quick-and-dirty, abridged version of that guide.

### Installation

[Install](Help/Reading.md#installation-of-packages) the [mumble-server](https://archlinux.org/packages/?name=mumble-server) package.

The post-install script will tell you to reload dbus and set the supervisor password. SQLite is used as the default database. The default configuration does not use dbus, so you can ignore that if you want. Setting the supervisor password is recommended, however.

#### Set supervisor password

To set the supervisor password, run this command as the mumble-server user (default `_mumble-server`):

```
[_mumble-server]$ mumble-server -ini /etc/mumble/mumble-server.ini -supw PASSWORD
```

This will also create a SQLite database in the defined directory inside of the configuration file `/etc/mumble/mumble-server.ini`

### Configuration

#### Network

If you use a [firewall](Category/Firewalls.md), you will need to open TCP and UDP ports 64738. Depending on your network, you may also need to set a static IP, port forwarding, etc.

#### Configuration File

The default Murmur configuration file is at `/etc/mumble/mumble-server.ini` and is heavily commented. Reading through all the comments is highly recommended. More information can be found on the Mumble wiki [here](https://wiki.mumble.info/wiki/Murmur.ini).

#### Startup

[Enable/start](Help/Reading.md#control-of-systemd-units) `mumble-server.service`. If all went smoothly, you should have a functioning Murmur server.

#### SSL/TLS

By default, mumble-server will auto-generate a certificate for you and use that.

Alternatively, you can use either a self-signed certificate as described in [OpenSSL](OpenSSL.md), or a publicly trusted one with [Let's Encrypt](Certbot.md).

Edit `mumble-server.ini` and tell it where your key and cert are:

`/etc/mumble/mumble-server.ini`
```
sslCert=/etc/letsencrypt/live/$domain/cert.pem
sslKey=/etc/letsencrypt/live/$domain/privkey.pem
sslCA=/etc/letsencrypt/live/$domain/fullchain.pem
```

> **Tip:** `SIGUSR1` can be used to live-reload SSL settings since version 1.3.0 [\[1\]](https://github.com/mumble-voip/mumble/commit/1742f8698377b187a6dabc0047ab64e4ad00dc35).
>
> For example, if using a [certbot systemd unit](Certbot.md#systemd), adding this to the end of the `ExecStart` line in the unit file would reload the certificate after a new one is issued:
> ```
> --deploy-hook "/usr/bin/killall -SIGUSR1 mumble-server"
> ```

## Troubleshooting

### Push-to-talk on Wayland

Currently with [Wayland](Wayland.md)/[GNOME](GNOME.md)/[Sway](Sway.md), push-to-talk will not work without the window being in focus. [Wayland](Wayland.md) does not allow clients that are not focused to sniff input. This is considered a security feature.

Since Mumble 1.4, the Mumble IPC [can be used](https://github.com/mumble-voip/mumble/pull/3675) to toggle push-to-talk. These commands can be bound to global hotkeys in your Wayland compositor:

```
$ mumble rpc starttalking
$ mumble rpc stoptalking
```
