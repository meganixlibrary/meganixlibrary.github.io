---
title: "GoldenDict"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GoldenDict"
license: "GFDL-1.3-or-later"
categories: ["Dictionaries"]
revision: 783551
updated: "2023-07-22"
---

# GoldenDict

[GoldenDict](http://goldendict.org) is a feature-rich dictionary lookup program.

## Installation

There are several packages available to [install](Help/Reading.md#installation-of-packages) GoldenDict with:

- [goldendict](https://aur.archlinux.org/packages/goldendict/) (AUR) and [goldendict-git](https://aur.archlinux.org/packages/goldendict-git/) (AUR) — Original version;
- [goldendict-ng](https://aur.archlinux.org/packages/goldendict-ng/) (AUR) and [goldendict-ng-git](https://aur.archlinux.org/packages/goldendict-ng-git/) (AUR) — A fork that includes countless fixes and improvements.

## Configuration

### Offline dictionary lookup with dictd

First `dictd` must be configured for hosting offline dictionaries. See [Dictd#Hosting offline dictionaries](Dictd.md#hosting-offline-dictionaries).

Once the dictionaries have been installed, and `dictd` has been configured, `goldendict` can be configured to access the `dictd` dictionary databases by following these steps:

- Press `F3` to bring up the *Dictionaries* window.
- Click on the *DICT servers* tab
- Click *Add...*
- Click to put a checkmark under *Enabled*
- Double click under *Address* and type: `dict://localhost`. Make sure to change `localhost` if `dictd` is running on another server.
- And finally click *OK*.
