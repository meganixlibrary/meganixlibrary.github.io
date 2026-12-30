---
title: "Dillo"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dillo"
license: "GFDL-1.3-or-later"
categories: ["Web browser"]
revision: 862081
updated: "2026-01-19"
---

# Dillo

[Dillo](https://dillo-browser.org/) is a multi-platform graphical web browser known for its speed and small footprint.

- Dillo is written in C and C++.
- Dillo is based on FLTK1.3, the Fast Light Toolkit.
- Dillo is free software made available under the terms of the GNU General Public License (GPLv3).
- Dillo strives to be friendly both to users and developers.
- Dillo helps web authors to comply with web standards by using the bug meter.

> **Note:** The **dillo.org** website has not been under Dillo developers' control since [2023-12](https://git.dillo-browser.org/dillo/commit/?id=58a950376b3c09098da3b286bb71b7b6eb4777d2) and is being filled with spam (e.g. a "Top 7 Most Secure Laptops" page). The project was moved to [GitHub](https://github.com/dillo-browser/dillo) at first, and then to its own [independent site](https://dillo-browser.org/news/migration-from-github/).

## Installation

[Install](Help/Reading.md#installation-of-packages) [dillo](https://archlinux.org/packages/?name=dillo).

## Configuration

### Enabling cookies in Dillo by default

Cookies are disabled by default for privacy reasons. If you want to enable them, read [FAQ entry](https://dillo-browser.org/old/FAQ.html#q8)

### Removing cookies

First, stop your plugins (dpis) with the following command:

```
$ dpidc stop
```

The cookies dpi will write any permanent (`ACCEPT`) cookies to disk, and temporary (`ACCEPT_SESSION`) cookies will be lost as the dpi exits.

Second, get rid of the permanent cookies by removing or editing your `~/.dillo/cookies.txt` file[\[1\]](https://dillo-browser.org/old/FAQ.html#q8).

## See also

- [Dillo Home Page](https://dillo-browser.org/)
