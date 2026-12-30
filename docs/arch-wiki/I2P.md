---
title: "I2P"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/I2P"
license: "GFDL-1.3-or-later"
categories: ["Anonymity networks", "Peer-to-peer"]
revision: 870343
updated: "2026-03-31"
---

# I2P

**Related articles**

- [Tor](Tor.md)
- [GNUnet](GNUnet.md)
- [Freenet](List_of_applications/Internet/network-connection.md#anonymizing-networks)

[I2P](https://i2p.net/en/about/intro) is an anonymizing network, offering a simple layer that identity-sensitive applications can use to securely communicate. All data is wrapped with several layers of encryption, and the network is both distributed and dynamic, with no trusted parties. Many applications are available that interface with I2P, including mail, peer-peer, IRC chat, and others.

Two implementations of I2P are as follows:

- [I2P](https://i2p.net/) — Written in Java. First development. Most interactive and user-friendly web user interface and features, has a built-in client of email (SusiMail) and torrent (I2PSnark).
- [i2pd](https://i2pd.website/) — Alternative development. Does not require Java, is written in C++, consumes less memory and CPU.

More, less stable, clients are listed on the i2p website [\[1\]](https://i2p.net/en/docs/overview/alternative-clients/).

## I2P (Java suite)

### Installation

The standard I2P suite is available with the [i2p](https://aur.archlinux.org/packages/i2p/) (AUR) and [i2p-bin](https://aur.archlinux.org/packages/i2p-bin/) (AUR) packages. Both require a [Java](Java.md) Runtime Environment. A recent Sun/Oracle Java or [OpenJDK](Java.md#openjdk) version with "mixed mode" support is recommended, "interpreted mode" could result in performance degradation, check with "java -version".

The I2P homepage also provides a [pre-compiled binary](https://i2p.net/en/download#unix) which includes command line (headless) option and can be installed in the user's home directory. Such an installation will auto update through the i2p network with signed zip packages directly from the i2p developers.

### Usage

[Start/enable](Help/Reading.md#control-of-systemd-units) `i2prouter.service` in case of [i2p](https://aur.archlinux.org/packages/i2p/) (AUR). For the pre-compiled binary, run `i2prouter` in a terminal and see the available options.

Open your browser of choice and visit the I2P welcome page at `127.0.0.1:7657` for the suite (see the [FAQ](https://i2p.net/en/faq)). From here you can navigate to I2Ps configuration and statistics pages, and links to [Eepsites](https://en.wikipedia.org/wiki/Eepsite). Also, be aware that eepsites are unavailable until the daemon has bootstrapped to the network, which can take several minutes. In order to visit eepsites configure your browser to use the local proxy:

```
HTTP  127.0.0.1 4444
```

### Eepsite

To make an eepsite, follow the I2P [instructions](http://127.0.0.1:7658), but keep in mind that the home directory will apply to the i2p user whose home directory is `/opt/i2p` as shown in the AUR [i2p.install](https://aur.archlinux.org/cgit/aur.git/tree/i2p.install?h=i2p) file.

## i2pd (C++ Alternative)

### Installation

Install the [i2pd](https://archlinux.org/packages/?name=i2pd) package for the daemon written in C++ which may suit hardware with limited resources or [i2pd-git](https://aur.archlinux.org/packages/i2pd-git/) (AUR) for the development version.

### Usage

[Start/enable](Help/Reading.md#control-of-systemd-units) `i2pd.service`.

The configuration is made in `/etc/i2pd/i2pd.conf`. Open your browser of choice and visit the I2P welcome page at `127.0.0.1:7070` In order to visit eepsites configure your browser to use the local proxy:

```
HTTP  127.0.0.1 4444
SOCKS 127.0.0.1 4447
```

i2pd has no built-in email client, filesharing or webserver for Eepsite. See the How-To / Tutorials in [upstream documentation](https://i2pd.readthedocs.io/en/latest) for more details, also for chat servers, XMPP / Jabber or RetroShare.

### Eepsite

Tools required to register your site on http://reg.i2p/add and/or http://stats.i2p/i2p/addkey.html are included in [i2pd-tools-git](https://aur.archlinux.org/packages/i2pd-tools-git/) (AUR), see the [readme](https://github.com/PurpleI2P/i2pd-tools/?tab=readme-ov-file#tools-included) for usage documentation.

## Troubleshooting

### Firefox: wrong redirect to a search engine

After entering an i2p page, e.g. "zzz.i2p" Firefox will try to redirect wrongly to duckduckgo.com or www.google.com. Since most i2p does not provide https, enter your address always explicit with the http protocol prefix, e.g. http://zzz.i2p/

Alternatively, navigate to about:config and create a new boolean config variable named `browser.fixup.domainsuffixwhitelist.i2p` and set its value to `true`.

## See also

- [I2P FAQ](https://i2p.net/en/faq)
- [I2P on Wikipedia](https://en.wikipedia.org/wiki/I2P)
- [I2P Homepage mirror](http://www.i2pproject.net)
- [i2pd daemon homepage](https://i2pd.website/)
- [i2pd documentation](https://i2pd.readthedocs.io/en/latest/)
