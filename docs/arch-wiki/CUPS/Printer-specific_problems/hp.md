---
title: "CUPS/Printer-specific problems: HP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CUPS/Printer-specific_problems#HP"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 886201
updated: "2026-09-25"
part_of: "CUPS/Printer-specific_problems.md"
---

# CUPS/Printer-specific problems: HP

Most HP printers will use [hplip](https://archlinux.org/packages/?name=hplip), see also [CUPS/Troubleshooting#HP issues](../Troubleshooting.md#hp-issues).

Some may use [hpoj](https://aur.archlinux.org/packages/hpoj/) (AUR), while for multifunction laser printers [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) might be required. Some laser printers are also supported by [foo2zjs-nightly](https://aur.archlinux.org/packages/foo2zjs-nightly/) (AUR).

Notice that if `lpinfo -m` tells you that the driver "requires proprietary plugin", you need to install [hplip-plugin](https://aur.archlinux.org/packages/hplip-plugin/) (AUR).

| Printer | Driver/filter | Notes |
|---|---|---|
| DeskJet 710C | [pnm2ppa](https://aur.archlinux.org/packages/pnm2ppa/) (AUR) |  |
| DeskJet 712C | [pnm2ppa](https://aur.archlinux.org/packages/pnm2ppa/) (AUR) |  |
| DeskJet 720C | [pnm2ppa](https://aur.archlinux.org/packages/pnm2ppa/) (AUR) |  |
| DeskJet 722C | [pnm2ppa](https://aur.archlinux.org/packages/pnm2ppa/) (AUR) |  |
| DeskJet 820se | [pnm2ppa](https://aur.archlinux.org/packages/pnm2ppa/) (AUR) |  |
| DeskJet 820Cxi | [pnm2ppa](https://aur.archlinux.org/packages/pnm2ppa/) (AUR) |  |
| DeskJet 1000Cse | [pnm2ppa](https://aur.archlinux.org/packages/pnm2ppa/) (AUR) |  |
| DeskJet 1000Cxi | [pnm2ppa](https://aur.archlinux.org/packages/pnm2ppa/) (AUR) |  |
| LaserJet MFP M433 | [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) |  |
| LaserJet MFP M436 | [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) |  |
| LaserJet MFP M72625 72630 | [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) |  |
| Laser 10x Series | [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) |  |
| Laser MFP 13x Series | [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) |  |
| Color Laser 15x Series | [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) |  |
| Color Laser MFP 17x Series | [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) |  |
| LaserJet 1200 | [hplip](https://archlinux.org/packages/?name=hplip) | Use `hp-laserjet_1200-pcl3.ppd.gz` driver. The postscript driver that `hp-setup` suggests is slow and buggy |
| **Printer** | **Driver/filter** | **Notes** |

## HPLIP

> **Note:**
> - As of hplip v3.17.11, hpijs is no longer available. If you have printers using hpijs they will fail to print. You must modify them and select the new hpcups driver instead.
> - Since at least with [hplip](https://archlinux.org/packages/?name=hplip) v3.22.10, *hp-setup* crashes when it uses `hpfax://` to access a printer, with the message `Unable to communicate with the device. Please check the device and try again`. This is likely due to the missing [hplip-plugin](https://aur.archlinux.org/packages/hplip-plugin/) (AUR), but can be bypassed by disabling fax support on the printer itself.
> - As of hplip v3.24.4, `hp-setup` crashes when you manually supply a path to the PPD. See [this bug report](https://bugs.launchpad.net/hplip/+bug/1814272) for a patch

[hplip](https://archlinux.org/packages/?name=hplip) provides drivers for HP DeskJet, OfficeJet, Photosmart, Business Inkjet, and some LaserJet printers, and also provides an easy to use setup tool. See <https://developers.hp.com/hp-linux-imaging-and-printing/supported_devices/index> for the list of supported printers.

hplip requires [python-pyqt5](https://archlinux.org/packages/?name=python-pyqt5) to run the GUI qt frontend. hp-setup requires [CUPS](../../CUPS.md) to be installed and `cups.service` to be started to save the printer. hp-setup also requires the lsusb software, which is provided by the [usbutils](https://archlinux.org/packages/?name=usbutils) package.

To run the setup tool with the GUI qt frontend:

```
$ hp-setup -u
```

To run the setup tool with the command line frontend:

```
$ hp-setup -i
```

To set up directly the configuration of a network connected HP printer:

```
$ hp-setup -i ip_address
```

To run systray spool manager:

```
$ hp-systray
```

To generate a URI for a given ip address:

```
# hp-makeuri <ip address>
```

PPD files are in `/usr/share/ppd/HP/`.

If your printer is [listed as requiring a binary plugin](https://developers.hp.com/hp-linux-imaging-and-printing/binary_plugin.html), install the [hplip-plugin](https://aur.archlinux.org/packages/hplip-plugin/) (AUR) package from [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). If the binary plugin [hplip-plugin](https://aur.archlinux.org/packages/hplip-plugin/) (AUR) is a requirement you will need to [start](../../Help/Reading.md#control-of-systemd-units) the `cups.service` before the PPD is recognized by [hplip](https://archlinux.org/packages/?name=hplip). If that does not work, reboot and log in with the printer *off*. Then switch it on and run a test print.

> **Note:** [hplip](https://archlinux.org/packages/?name=hplip) depends on [foomatic-db-engine](https://archlinux.org/packages/?name=foomatic-db-engine) which prevents the drivers list from appearing when a printer is added to CUPS via the web user interface (`Unable to get list of printer drivers`). Possible workarounds:
> - **Either:** Install [hplip](https://archlinux.org/packages/?name=hplip) first, then retrieve the PPD file that matches your printer from `/usr/share/ppd/HP/`. Next, remove [hplip](https://archlinux.org/packages/?name=hplip) entirely as well as any unnecessary dependencies. Finally, install the printer manually using the CUPS web UI, selecting the PPD file you retrieved, and then re-install [hplip](https://archlinux.org/packages/?name=hplip). After a reboot, you should have a fully working printer.
> - **Or:** Remove [hplip](https://archlinux.org/packages/?name=hplip), [foomatic-db](https://archlinux.org/packages/?name=foomatic-db) and [foomatic-db-engine](https://archlinux.org/packages/?name=foomatic-db-engine) along with any unnecessary dependencies. Reinstall [hplip](https://archlinux.org/packages/?name=hplip) and restart CUPS. Install your printer using the CUPS web UI, which should now be able to find the drivers automatically. No reboot needed.

## HPULD

See [Debian:CUPSPrintQueues#hpuld](https://wiki.debian.org/CUPSPrintQueues#hpuld) for more information.

The package [hpuld](https://aur.archlinux.org/packages/hpuld/) (AUR) collects the sparse "HP + ULD" packages into one single package.

## foo2zjs

[foo2zjs](https://web.archive.org/web/20210129024712/http://foo2zjs.rkkda.com/) supports some HP LaserJet printers. As of June 2018 the hplip package interferes with [foo2zjs-nightly](https://aur.archlinux.org/packages/foo2zjs-nightly/) (AUR), as described at [this forum post](https://bbs.archlinux.org/viewtopic.php?pid=1662809) and [FS#58815](https://bugs.archlinux.org/task/58815).
