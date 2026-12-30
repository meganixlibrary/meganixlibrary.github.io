---
title: "Radicale"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Radicale"
license: "GFDL-1.3-or-later"
categories: ["WebDAV"]
revision: 871348
updated: "2026-04-16"
---

# Radicale

**Related articles**

- [DAViCal](DAViCal.md)

[Radicale](https://radicale.org/) is a server designed to support the CalDav and CardDav protocols. It operates either as a standalone package using its own internal http server or can be integrated with an existing webserver.

> **Note:** Not to be confused with the p2p git network [Radicle](Radicle.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [radicale](https://archlinux.org/packages/?name=radicale) package.

The package creates the `radicale` user and service as per the [Radicale systemd instructions](https://radicale.org/v3.html#running-as-a-service), along with the `/var/lib/radicale/collections` data folder, so you can just [enable](Help/Reading.md#control-of-systemd-units) `radicale.service`.

## Configuration

The easiest thing is to follow the instructions at the [Radicale](https://radicale.org/v3.html) website.

The main configuration file is located at `/etc/radicale/config`

If this is setup on a remote / headless system, consider adding the `hosts` option to enable remote access to the built-in web interface.

Many of the configuration options can be changed on the command-line:

```
$ radicale --help
```

### Authentication

By default, **anyone** can access the web interface and create address books or calendars, so authentication should be considered.

Authentication is controlled by `/etc/radicale/users` which can use Apache httpasswd formatted passwords (as well as plaintext & other options). If you are not planning to install [Apache HTTP Server](Apache_HTTP_Server.md), you can just use [htpasswd](https://aur.archlinux.org/packages/htpasswd/) (AUR), [apache-tools](https://aur.archlinux.org/packages/apache-tools/) (AUR), or an online htpasswd generator to generate the `user:password` hashes.

### Non-default Storage Location

By default, the Radicale package comes configured to store data in `/var/lib/radicale/collections`. If you want to change this you can specify another location in the configuration file but you must also adjust the [systemd](Systemd.md) configuration. The included `radicale.service` file sets `ProtectSystem=strict` which means [systemd](Systemd.md) will not allow the service read-write access to any area outside `/var/lib/radicale/`. To get around this create a [drop-in file](Systemd.md#drop-in-files) with the following contents:

`/etc/systemd/system/radicale.service.d/override.conf`
```
[Service]
ReadWritePaths=/path/to/storage
```

You can now tell Radicale to use your chosen location by editing the config file as in the [Radicale documentation](https://radicale.org/v3.html#storage):

`/etc/radicale/config`
```
[storage]
filesystem_folder = /path/to/storage
```

Changing `/path/to/storage` in both files to your chosen location.

## Integration

### Web Servers

Radicale provides its own web server (initially restricted to `localhost` only, accessible at `localhost:5232` with any username and password), but it can be integrated with HTTP webservers like [Apache HTTP Server](Apache_HTTP_Server.md) via Reverse Proxy or the WSGI interface.

## Client support

Since it uses the CalDav and CardDav protocols, it should support most clients, particularly the [officially supported](https://radicale.org/v3.html#supported-clients).

The following list may or may not be accurate:

- [Thunderbird](Thunderbird.md)
  - To add calendars, on the calendar view click on "New Calendar" -> On the network, in the location field add the root address radicale is listening to, for instance [`http://localhost:5232`](http://localhost:5232), not the address of a single calendar, and Thunderbird will automatically discover all the calendars shared by radicale
- [GNOME/Evolution](GNOME/Evolution.md), Contacts and Calendar
- KOrganizer ([korganizer](https://archlinux.org/packages/?name=korganizer))
- InfCloud ([infcloud](https://aur.archlinux.org/packages/infcloud/) (AUR)), CalDavZAP, CardDavMATE
- syncEvolution ([syncevolution](https://aur.archlinux.org/packages/syncevolution/) (AUR))
- [DAVx⁵](https://github.com/bitfireAT/davx5-ose), [Infomaniak kSync](https://f-droid.org/en/packages/com.infomaniak.sync/), [Simple Contacts Pro SE](https://f-droid.org/en/packages/de.ritscher.simplemobiletools.contacts.pro/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-16—HTTP 404\] for Android ([ICSx⁵](https://github.com/bitfireAT/icsx5) will also works for single calendars, but DAVx⁵ is highly recommended over it for full experience, as will automatically detect all calendars and addressbooks that radicale exposes).
- Mac OSX Calendar/Contacts
- Apple iOS
  - Note that iOS requires a SSL in order to sync CalDAV/CarDAV (as of iOS14 self-signed SSL is sufficient for Radicale to integrate as an account) [\[1\]](https://github.com/Kozea/Radicale/issues/740), this can be created by following the instructions in [OpenSSL#Generate a self-signed certificate with private key in a single command](OpenSSL.md#generate-a-self-signed-certificate-with-private-key-in-a-single-command).
    - Note also that key sizes must be greater than 2048 bits [\[2\]](https://support.apple.com/en-au/HT210176)

## See also

- [Project Website](https://radicale.org/)
