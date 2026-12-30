---
title: "Gemini"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gemini"
license: "GFDL-1.3-or-later"
categories: ["Protocols"]
revision: 821083
updated: "2024-11-21"
---

# Gemini

[Gemini](https://en.wikipedia.org/wiki/Gemini_%28protocol%29) is a new, collaboratively designed internet protocol, which explores the space inbetween [gopher](Gopher.md) and the web, striving to address (perceived) limitations of one while avoiding the (undeniable) pitfalls of the other.

## agate server

[agate](https://github.com/mbrubeck/agate) is a simple server for the Gemini hypertext protocol, written in [Rust](Rust.md). Agate has very few features, and can only serve static files. It uses async I/O, and should be quite efficient even when running on low-end hardware and serving many concurrent requests.

### Installation

[Install](Help/Reading.md#installation-of-packages) the [agate](https://aur.archlinux.org/packages/agate/) (AUR) package.

### Configuration

Generate a self-signed TLS certificate and private key. For example, if you have OpenSSL 1.1 installed, you can use a command like the following. (Replace the hostname `example.com` with the address of your Gemini server.)

```
$ openssl req -x509 -newkey rsa:4096 -keyout key.rsa -out cert.pem \
     -days 3650 -nodes -subj "/CN=example.com"
```

Run the server. You can use the following arguments to specify the locations of the content directory, certificate and key files, IP address and port to listen on, host name to expect in request URLs, and default language code(s) to include in the MIME type for for text/gemini files: (Again replace the hostname `example.com` with the address of your Gemini server.)

```
$ agate --content path/to/content/ \
       --key key.rsa \
       --cert cert.pem \
       --addr [::]:1965 \
       --addr 0.0.0.0:1965 \
       --hostname example.com \
       --lang en-US
```

## Gemini clients

### Terminal clients

- [amfora](https://archlinux.org/packages/?name=amfora) ([Go](Go.md)), a "fancy" terminal client.
- [asuka-git](https://aur.archlinux.org/packages/asuka-git/) (AUR) ([Rust](Rust.md)), an NCurses-based terminal client.
- [av-98](https://aur.archlinux.org/packages/av-98/) (AUR) ([Python](Python.md)), a terminal client derived from the popular VF-1 Gopher client.
- [bombadillo-git](https://aur.archlinux.org/packages/bombadillo-git/) (AUR) ([Go](Go.md)), a combined Gopher and Gemini terminal client with vim-inspired key mappings.
- [Elpher](https://thelambdalab.xyz/elpher/) ([Emacs](Emacs.md)), a combined Gopher and Gemini client for the popular text editor / operating system.

### Graphical clients

- [castor](https://aur.archlinux.org/packages/castor/) (AUR) ([Rust](Rust.md), [GTK](GTK.md)), one of the earliest GUI clients, supporting Gemini, Gopher and finger.
- [kristall](https://aur.archlinux.org/packages/kristall/) (AUR) ([C++](C.md), [Qt](Qt.md)), a combined Gopher and Gemini GUI client.
- [lagrange](https://aur.archlinux.org/packages/lagrange/) (AUR) ([C](C.md), [SDL](https://www.libsdl.org/)), a beautiful tabbed GUI client with prebuilt binaries for Windows and MacOS.

## Web proxies

You can use one of the web proxies below to explore Geminispace from your web browser.

- [Mozz.us portal](https://portal.mozz.us/gemini/gemini.circumlunar.space/)
- [geminize](https://addons.mozilla.org/firefox/addon/geminize/) (Firefox extension)

## See also

- [Project Gemini](https://geminiprotocol.net/)
- [Awesome Gemini](https://github.com/kr1sp1n/awesome-gemini)
- [Gemini clients and servers and software in general](https://geminiprotocol.net/software/)
