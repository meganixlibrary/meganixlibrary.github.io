---
title: "XRootD"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XRootD"
license: "GFDL-1.3-or-later"
categories: ["Servers"]
revision: 879067
updated: "2026-06-11"
---

# XRootD

[XRootD](https://xrootd.org/) is a framework for sharing massive amount of data across distributed storages. It was developed for high-energy physics applications, such as experiments at SLAC or LHC (Large Hadron Collider), and currently used by various research computing grids, such as [Worldwide LHC Computing Grid](https://wlcg.web.cern.ch/) and [Open Science Grid](https://osg-htc.org/) which provides HTC (high throughput computing) to researchers worldwide.

XRootD consists of two daemons:`xrootd` which manages storage and `cmsd` which controls the data flow.

## Installation

It can be [installed](Help/Reading.md#installation-of-packages) with the [xrootd](https://archlinux.org/packages/?name=xrootd) package.

Currently there are no additional interfaces, such as systemd units, included in the package.

## Configuration

> **This article or section needs expansion.** **Reason:** Some links to basic instructions are necessary. A user may want to know how to allocate/limit resources made available. (Discuss in [Talk:XRootD](https://wiki.archlinux.org/title/Talk:XRootD))
