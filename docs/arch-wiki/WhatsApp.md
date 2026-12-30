---
title: "WhatsApp"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/WhatsApp"
license: "GFDL-1.3-or-later"
categories: ["Instant messaging"]
revision: 885930
updated: "2026-09-19"
---

# WhatsApp

[WhatsApp](https://en.wikipedia.org/wiki/WhatsApp) is a mobile-first instant messaging service owned by Meta, featuring end-to-end encryption. It requires an active mobile phone number and data connection to operate.

> **Warning:** There is no official WhatsApp desktop client for Linux, and Meta has strictly attempted to ban third-party clients and plugins using their protocol. On Arch Linux, desktop access is provided strictly through community-maintained wrappers or electron instances via the AUR. Users may want to avoid using WhatsApp altogether in favor of IM services with more openness, such as [XMPP](Category/XMPP.md), [signal-desktop](https://archlinux.org/packages/?name=signal-desktop), [Telegram](Telegram.md), or [Matrix](Matrix.md).

## Installation

You can use one of following methods in order to use WhatsApp in Arch:

### Web

[WhatsApp Web](https://web.whatsapp.com), the only official way of using WhatsApp on Linux.

> **Tip:** For Chromium users who use only one profile:
> - Create and configure a new Chromium profile.
> - Open WhatsApp Web in the new profile.
> - Install WhatsApp Web as an app (*Hamburger menu > Cast, save, and share > Install WhatsApp Web...*).
> - Set the `--profile-directory=Default` flag. See [Chromium#Making flags persistent](Chromium.md#making-flags-persistent) for more details.
>
> This way, WhatsApp Web will always open in the new profile while links and other shortcuts will open in your default profile. You can clear browsing data without worrying about it clearing your WhatsApp login.

### Web-based clients

- **ElecWhat** — Simple and stable WhatsApp client. Uses system [electron](https://archlinux.org/packages/?name=electron) package to save resources.
  <https://github.com/piec/elecwhat/> || [elecwhat-bin](https://aur.archlinux.org/packages/elecwhat-bin/) (AUR)

- **Ferdium** — A community fork of *franz*, previously created to offer an alternative to *ferdi*.
  <https://ferdium.org/> || [ferdium](https://aur.archlinux.org/packages/ferdium/) (AUR)

- **Franz** — An open-source Chrome-based application that can be used for web-based interface of various instant messaging software including WhatsApp.
  <https://meetfranz.com/> || [franz](https://aur.archlinux.org/packages/franz/) (AUR)

- **Hamsket** — A GPL-licensed alternative to Franz, forked from the last open sources of Rambox. Unmaintained.
  <https://github.com/TheGoddessInari/hamsket> || [hamsket](https://aur.archlinux.org/packages/hamsket/) (AUR)

- **Karere** — A fast, native WhatsApp client for Linux with GTK4/LibAdwaita + WebKitGTK.
  <https://github.com/tobagin/karere> || [karere](https://aur.archlinux.org/packages/karere/) (AUR)

- **Silos** — Another web-app container for multimedia apps like WhatsApp web.
  <https://github.com/intersimone999/pyqtws> || [silos](https://aur.archlinux.org/packages/silos/) (AUR)

- **WALC** — An unofficial WhatsApp Desktop client for Linux systems.
  <https://github.com/WAClient/WALC> || [walc](https://aur.archlinux.org/packages/walc/) (AUR)

- **WasIstLos (formerly WhatsApp for Linux)** — An unofficial WhatsApp desktop application for Linux.
  <https://github.com/xeco23/WasIstLos> || [wasistlos](https://aur.archlinux.org/packages/wasistlos/) (AUR)

- **WhatsDesk** — A desktop wrapper of WhatsApp Web built using Electron.
  <https://gitlab.com/zerkc/whatsdesk/> || [whatsdesk-bin](https://aur.archlinux.org/packages/whatsdesk-bin/) (AUR)

- **Whatsie** — A desktop wrapper of WhatsApp Web built using Qt WebEngine.
  <https://github.com/keshavbhatt/whatsie> || [whatsie-git](https://aur.archlinux.org/packages/whatsie-git/) (AUR)

- **WhatsTux** — A Rust and GTK WhatsApp Web Client.
  <https://gitlab.com/nexxontech/whatstux> || [whatstux](https://aur.archlinux.org/packages/whatstux/) (AUR)

- **ZapZap** — A WhatsApp desktop application written in PyQt6 + PyQt6-WebEngine.
  <https://rtosta.com/zapzap> || [zapzap](https://aur.archlinux.org/packages/zapzap/) (AUR)

### TUI-based clients

- **whatscli** — TUI-based experimental WhatsApp application. Supports [Vim](Vim.md)-like navigation natively.
  <https://github.com/normen/whatscli> || [whatscli](https://aur.archlinux.org/packages/whatscli/) (AUR)

- **nchat** — A terminal-based chat client with support for WhatsApp.
  <https://github.com/d99kris/nchat> || [nchat-git](https://aur.archlinux.org/packages/nchat-git/) (AUR)
