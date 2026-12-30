---
title: "qBittorrent"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QBittorrent"
license: "GFDL-1.3-or-later"
categories: ["BitTorrent"]
revision: 879736
updated: "2026-06-20"
---

# qBittorrent

[qBittorrent](https://www.qbittorrent.org/) is an open source and cross-platform [BitTorrent](Category/BitTorrent.md) client written in [C++](C.md), [Qt](Qt.md) and [Python](Python.md) (optional search engine), using [libtorrent-rasterbar](https://archlinux.org/packages/?name=libtorrent-rasterbar) library.

It is fast, stable and light, supports unicode and provides an integrated search engine. It comes with UPnP/NAT-PMP port forwarding, encryption, FAST extension and PeX support.

## Installation

There are two packages in official repositories to [install](Help/Reading.md#installation-of-packages) qBittorrent with:

- **qBittorrent** — [Qt](Qt.md) graphical interface and [#Web interface](QBittorrent.md#web-interface).
  <https://github.com/qbittorrent/qBittorrent> || [qbittorrent](https://archlinux.org/packages/?name=qbittorrent)

- **qBittorrent-nox** — Without graphical interface (nox -> no X server).
  <https://github.com/qbittorrent/qBittorrent> || [qbittorrent-nox](https://archlinux.org/packages/?name=qbittorrent-nox)

> **Note:** Although [qbittorrent-nox](https://archlinux.org/packages/?name=qbittorrent-nox) does not directly depend on [Xorg](Xorg.md), its dependency [qt6-base](https://archlinux.org/packages/?name=qt6-base) currently depends on X facilities and [Mesa](OpenGL.md), which would increase about 300M installation size. To minimize the installation size, install [qt6-base-headless](https://aur.archlinux.org/packages/qt6-base-headless/) (AUR) instead of [qt6-base](https://archlinux.org/packages/?name=qt6-base) before installing [qbittorrent-nox](https://archlinux.org/packages/?name=qbittorrent-nox). It may also be necessary to install [shared-mime-info](https://archlinux.org/packages/?name=shared-mime-info) with newer versions of [qt6-base-headless](https://aur.archlinux.org/packages/qt6-base-headless/) (AUR).

## Configuration

A configuration file is created at `~/.config/qBittorrent/qBittorrent.conf`[\[1\]](https://github.com/qbittorrent/qBittorrent/wiki/Frequently-Asked-Questions#Where_does_qBittorrent_save_its_settings) upon running the program the first time.

### Autostart

> **Tip:** To modify the settings (i.e. port) use an environment variable (for port it is QBT_WEBUI_PORT) by using a [drop-in file](Systemd.md#drop-in-files) for its systemd unit. Run `qbittorrent-nox --help` to learn more about other environment variables (this information is not stated in the manual).

#### Running as the package-created qbt user

As of [qbittorrent-nox](https://archlinux.org/packages/?name=qbittorrent-nox)-5.0.4-3, an unprivilleged user, qbt, will be created upon installation. The package also ships with `qbittorrent-nox.service` in which this user is hardcoded.

To see the OTP to the WebGUI upon starting the daemon, review the output of: `systemctl status qbittorrent-nox`.

In order to prevent the legal disclaimer from being written to journalctl, edit:

`/var/lib/qbittorrent/.config/qBittorrent/qBittorrent.conf`
```
[LegalNotice]
Accepted=true
```

#### Running as any user

Another option is to run the `qbittorrent-nox@.service` in which QBittorrent will run as the user defined.

## Search engine

The optional search engine may be enabled through the menu *View > Search Engine*, which opens the *Search* tab.

### Search plugins

Default trackers can be added/enabled in the *Search* tab by opening the tracker window with *Search plugins...* (bottom right) and pressing *Check for updates*. More unofficial search plugins can be found [here](https://plugins.qbittorrent.org).

## Web interface

### Default location

By default, qBittorrent will listen on all [interfaces](Network_configuration.md#network-interfaces) on port 8080. Thus it is accessible at `http://HOST_IP:8080`.

> **Tip:** HTTPS is not enabled by default. See the [upstream documentation](https://github.com/qbittorrent/qBittorrent/wiki/Linux-WebUI-setting-up-HTTPS-with-self-signed-SSL-certificates) for instructions on creating and using self-signed TLS certificates.

### Default username & password

The default username is `admin` and the default password for versions before 5.0.0 is `adminadmin`. Versions 5.0.0 and above generate a random password visible in console until manually saved to prevent unauthorized access. See [here](https://github.com/qbittorrent/qBittorrent/pull/19777) for more information related to this change.

### Allow access without username & password

> **Warning:** This may allow any program with access to localhost to start torrents or see what you are torrenting. This can include web pages running inside a web browser.

In a home environment, it is often desirable to allow access to the Web UI without having to input a username and password. This can be configured in the Web UI itself after logging in using the default username and password.

Alternatively, to avoid logging in for the first time, add this section:

`~/.config/qBittorrent/qBittorrent.conf`
```
[Preferences]
WebUI\AuthSubnetWhitelist=192.168.1.0/24
WebUI\AuthSubnetWhitelistEnabled=true
WebUI\UseUPnP=false
```

The above configuration items will:

- Allow clients logging in from *192.168.1.0/24* to access the Web UI without having to enter a username and password.
- Disable UPnP for the Web UI, so that the Web UI will not be accessible from outside the network.

After that, [reload](Help/Reading.md#control-of-systemd-units) `qbittorrent-nox@username.service`.

### Reverse proxy configuration

#### nginx

Refer to [qbittorrent wiki](https://github.com/qbittorrent/qBittorrent/wiki/NGINX-Reverse-Proxy-for-Web-UI)

## Themes

### Unofficial themes

- [How to use custom UI themes](https://github.com/qbittorrent/qBittorrent/wiki/How-to-use-custom-UI-themes)
- [List of known qBittorrent themes](https://github.com/qbittorrent/qBittorrent/wiki/List-of-known-qBittorrent-themes)

## Troubleshooting

### qBittorrent stopped downloading (after reopening)

Sometimes, the `nova` component of the search engines does not terminate after closing [qbittorrent](https://archlinux.org/packages/?name=qbittorrent). Doing so, it binds the corresponding port, if one was set. Thus, one has to manually terminate the `nova` plugins:

```
$ killall nova
```

### Unable to download I2P torrents

Most [I2P](I2P.md) specific torrent clients do not implement encryption due to [I2P](I2P.md) being already encrypted. This means if you have "Encryption Mode" set to "Require encryption" or `Session\Encryption` set to `1` in `qBittorrent.conf` then downloading will not work.

## See also

- [qBittorrent official website](https://www.qbittorrent.org/)
- [qBittorrent wiki on GitHub](https://github.com/qbittorrent/qBittorrent/wiki)
- [Wikipedia:qBittorrent](https://en.wikipedia.org/wiki/qBittorrent)
