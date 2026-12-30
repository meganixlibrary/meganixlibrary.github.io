---
title: "CUPS/Printer-specific problems: Lexmark"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CUPS/Printer-specific_problems#Lexmark"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 886201
updated: "2026-09-25"
part_of: "CUPS/Printer-specific_problems.md"
---

# CUPS/Printer-specific problems: Lexmark

Note that most Lexmark printers are now supported by CUPS without needing further installation. See also [SANE/Scanner-specific problems#Lexmark](../../SANE/Scanner-specific_problems.md#lexmark) for Lexmark scanners issues.

## Utilities

Lexmark provides a utility called *lexijtools* with the drivers.

## Custom drivers

> **This article or section is out of date.** **Reason:** This section was written before the i686 architecture stopped being supported. As such, it provides only an example with an i686 packages and needs to be updated by taking [32-bit package guidelines](https://wiki.archlinux.org/title/32-bit_package_guidelines) into consideration. (Discuss in [Talk:CUPS/Printer-specific problems](https://wiki.archlinux.org/title/Talk:CUPS/Printer-specific_problems))

Lexmark does provide Linux drivers for all their hardware. The following packages are required:

- [cups](https://archlinux.org/packages/?name=cups)
- [sane](https://archlinux.org/packages/?name=sane)
- [ncurses](https://archlinux.org/packages/?name=ncurses)
- [libusb](https://archlinux.org/packages/?name=libusb)
- [libxext](https://archlinux.org/packages/?name=libxext)
- [libxtst](https://archlinux.org/packages/?name=libxtst)
- [libxi](https://archlinux.org/packages/?name=libxi)
- [libstdc++5](https://aur.archlinux.org/packages/libstdc%2B%2B5/) (AUR)
- [krb5](https://archlinux.org/packages/?name=krb5)
- [lua](https://archlinux.org/packages/?name=lua) (for the automated installer)
- [Java](../../Java.md) (for the automated installer, and some of the Lexmark tools)

The drivers will need to be [downloaded](https://support.lexmark.com/en_us/drivers-downloads.html) from Lexmark's website. Preferably, create a package (see [Creating packages](https://wiki.archlinux.org/title/Creating_packages)) and install it. Here is a basic [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD) that still needs work but will give an idea of what is required.

`PKGBUILD`
```
# Contributor: Todd Partridge (Gen2ly) toddrpartridge (at) yahoo

pkgname=cups-lexmark-Z2300-2600
pkgver=1
pkgrel=1
pkgdesc="Lexmark Z2300 and 2600 Series printer driver for cups"
arch=('i686')
url="http://www.lexmark.com/"
license=('custom')
depends=('cups' 'glibc' 'ncurses' 'libusb' 'libxext' 'libxtst' 'libxi' 'libstdc++5' 'krb5' 'lua' 'java-runtime')
conflicts=('z600' 'cjlz35le-cups' 'cups-lexmark-700')
source=(lexmark-inkjet-08-driver-1.0-1.i386.tar.gz.sh)
md5sums=(3c37eb87e3dad4853bf29344f9695134)

package() {
  # Extract installer
  sh lexmark-inkjet-08-driver-1.0-1.i386.tar.gz.sh --target Installer-Files
  cd Installer-Files
  mkdir Driver
  tar xvvf instarchive_all --lzma -C Driver/
  cd Driver
  tar xv lexmark-inkjet-08-driver-1.0-1.i386.tar.gz -C $pkgdir
}
```

Keep in mind you can use the automated installer but doing so will leave the resulting changes untracked. The PPD will be installed into `/usr/local/lexmark/lxk08/etc/` or similar, depending on the printer model.
