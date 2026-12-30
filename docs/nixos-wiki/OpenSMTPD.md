---
title: "OpenSMTPD"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/OpenSMTPD"
license: "MIT"
updated: "2026-06-02"
revision: 32447
categories: ["Mail Server", "Server"]
---

# OpenSMTPD

> **This article or section needs to be expanded.**

[OpenSMTPD](https://www.opensmtpd.org/) is a simple mail server developed by the OpenBSD project.

## Installation

`/etc/nixos/configuration.nix`
```nix
services.opensmtpd.enable = true;
```
