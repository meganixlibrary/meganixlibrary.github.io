---
title: "CUPS/Printer-specific problems: Canon"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CUPS/Printer-specific_problems#Canon"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 886201
updated: "2026-09-25"
part_of: "CUPS/Printer-specific_problems.md"
---

# CUPS/Printer-specific problems: Canon

There are many possible drivers for Canon printers. [Many Canon printers](https://gimp-print.sourceforge.net/p_Supported_Printers.php) are supported by [Gutenprint](../../CUPS.md#gutenprint) and [foomatic-db-ppds](https://archlinux.org/packages/?name=foomatic-db-ppds). Some of Canon's LBP, iR, and MF printers use a driver supporting the UFR II/UFR II LT/LIPSLX protocols, [#UFRII](canon.md#ufrii) . Others use the [#CARPS](canon.md#carps), or [#cnijfilter](canon.md#cnijfilter) ([cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR)), or [Canon CAPT](../../Canon_CAPT.md) drivers.

| Printer | Driver/filter | Notes |
|---|---|---|
| iP4300 | [Gutenprint](../../CUPS.md#gutenprint) | Or use the [TurboPrint](https://www.turboprint.info/) driver. |
| PIXMA G4000 series | [Gutenprint](../../CUPS.md#gutenprint) | Misidentifies itself as Canon G3010 Series. Use Canon PIXMA G4000 - CUPS+Gutenprint driver instead. |
| MG8100 series | [Gutenprint](../../CUPS.md#gutenprint) | tested on a MG8150 |
| LBP810 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP1120 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP1210 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP2900 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3000 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3010 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3018 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3050 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3100 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3108 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3150 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3200 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3210 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3250 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3300 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3310 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP3500 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP5000 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP5050 series | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP5100 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP5300 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP6000 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP6018 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP6020 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP6200 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP6300 | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP6300n | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP6310dn | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP7010C | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP7018C | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP7200Cdn (network mode) | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP7200C series | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP7210Cdn | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP9100C | [Canon CAPT](../../Canon_CAPT.md) |  |
| LBP7110cw (network mode) | [cnrdrvcups-lb](https://aur.archlinux.org/packages/cnrdrvcups-lb/) (AUR) v 5.00 |  |
| LBP112 | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP113w | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP151dw | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP6018nl | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP6030 | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP6040 | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP6230 | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP6240 | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP7100c | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP7110c | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| LBP8100 | [cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) |  |
| MF216n (network over ldp) | [cndrvcups-lb-bin](https://aur.archlinux.org/packages/cndrvcups-lb-bin/) (AUR) |  |
| MF635Cx | [cndrvcups-lb-bin](https://aur.archlinux.org/packages/cndrvcups-lb-bin/) (AUR) |  |
| MF4720w | [cndrvcups-lb-bin](https://aur.archlinux.org/packages/cndrvcups-lb-bin/) (AUR) |  |
| MF4770n | [cndrvcups-lb-bin](https://aur.archlinux.org/packages/cndrvcups-lb-bin/) (AUR) |  |
| MF8080Cw | [cndrvcups-lb-bin](https://aur.archlinux.org/packages/cndrvcups-lb-bin/) (AUR) | See [CUPS#Network](../../CUPS.md#network) for discovery. |
| FAX-L400 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| FP-L170 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) | Should work, unverified. |
| ICD300 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| imageCLASS D300 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| L380 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) | Should work, unverified. |
| L389 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) | Should work, unverified. |
| L390 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| L408S | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| LASERCLASS 500 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) | Should work, unverified. |
| LC180 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| LC310 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| LC380S | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| LC398S | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| MF350 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) | Should work, unverified. |
| MF3110 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| MF5630 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| MF5650 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) | Should work, unverified. |
| MF5730 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| MF5750 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| MF5770 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| PC-D300 | [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR) |  |
| PIXMA iP110 | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA E4200 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) | Works in driverless mode. Nevertheless, [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) provides a PPD driver file if desired. See [CUPS#Network](../../CUPS.md#network) for discovery. |
| PIXMA TR150 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TS200 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MX490 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MX530 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TS700 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MB2300 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG2500 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG2900 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG3000 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TS3100 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TS3500 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG3600 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TS3700 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TR4500 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TR4700 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MB5450 | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG5620 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG5700 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG6600 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG6800 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TR7000 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TR7500 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG7500 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TS7700 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TR7800 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TS8050 | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) | Without [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) printing will fail with a filter error or you might get "Rendering Completed" and nothing will print. |
| PIXMA MG8200 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TR8350 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| MAXIFY GX1050 | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA TR8500 series | [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR) |  |
| PIXMA MG2400 series | [cnijfilter-mg2400series](https://aur.archlinux.org/packages/cnijfilter-mg2400series/) (AUR) |  |
| PIXMA MG4200 series | [cnijfilter-mg4200](https://aur.archlinux.org/packages/cnijfilter-mg4200/) (AUR) | Avoid the [web interface](../../CUPS.md#web-interface) when adding the printer as it will not find the PPD file. |
| PIXMA TR8600 series | [canon-tr8600-series](https://aur.archlinux.org/packages/canon-tr8600-series/) (AUR) |  |
| PIXMA TS9020 | [canon-ts9020](https://aur.archlinux.org/packages/canon-ts9020/) (AUR) |  |
| **Printer** | **Driver/filter** | **Notes** |

Some Canon printers will use a similar setup to the iP4500, so consider modifying the [cnijfilter-ip4500](https://aur.archlinux.org/packages/cnijfilter-ip4500/) (AUR) package for other, similar printers.

## UFRII

Many LBP, iR, and MF printers use a protocol that has had several names over the years: UFR II, UFR II LT, LIPSLX. There are multiple packages for these printers in AUR, and at least the imageCLASS MF4570dn is reported to only work with the older v3.70 version. The i-SENSYS MF633C is confirmed to work with the 6.00 version.

[cnrdrvcups-lb](https://aur.archlinux.org/packages/cnrdrvcups-lb/) (AUR) v 6.10: latest version built from source

[cnrdrvcups-lb-bin](https://aur.archlinux.org/packages/cnrdrvcups-lb-bin/) (AUR) v 6.00: binary build that allows choosing between repackaging rpm or deb build.

[ufrii-print](https://aur.archlinux.org/packages/ufrii-print/) (AUR) 3-1 : binary build that repackages the .deb archive from canon . pkgver does not reflect the driver version but the 3-1 uses version 6.20

Older versions

[cndrvcups-lb-bin](https://aur.archlinux.org/packages/cndrvcups-lb-bin/) (AUR) v3.70: uses Canon provided binaries with location/config adjustments to make them work on Arch Linux

[cndrvcups-lt](https://aur.archlinux.org/packages/cndrvcups-lt/) (AUR) v5.00: uses Canon provided binaries for other printers (e.g. LBP6030).

## CARPS

Some of Canon's printers use Canon's proprietary CARPS (*Canon Advanced Raster Printing System*) driver. [Rainbow Software](https://www.rainbow-software.org/2014/01/23/cups-driver-for-canon-carps-printers/) have managed to reverse engineer the CARPS data format and have successfully created a CARPS CUPS driver, which is available as [carps-cups-git](https://aur.archlinux.org/packages/carps-cups-git/) (AUR). The project's [GitHub](https://github.com/ondrej-zary/carps-cups) page includes a list of working printers.

## USB over IP (BJNP)

Some Canon printers use Canon's proprietary USB over IP BJNP protocol to communicate over the network. There is a CUPS backend for this, which is available as [cups-bjnp](https://aur.archlinux.org/packages/cups-bjnp/) (AUR).

## cnijfilter

Some printers using the cnijfilter drivers support the `cnijnet` protocol. To find the [printer URI](../../CUPS.md#printer-uri) run

```
$ cnijnetprn --search auto
```

and use the `cnijnet:/` URI in the output.

Other driver versions, as is the case for the current version of [cnijfilter2](https://aur.archlinux.org/packages/cnijfilter2/) (AUR), provide the `cnijlgmon3` binary to search for available printers.

`$ cnijlgmon3`
```
network cnijbe2://Canon/?port=net&serial=60-12-81-A7-7D-34 "Canon MB2300 series" "Canon-MB2300-series_60-12-81-A7-7D-34"
```

The printer can be added to cups using the `cnijbe2` url and an appropriate `.ppd` file, which should be shipped with your driver.

```
$ lpadmin -p CustomPrinterNameMB2300 -P /usr/share/cups/model/canonmb2300.ppd -v "cnijbe2://Canon/?port=net&serial=60-12-81-A7-7D-34" -E
```

The argument `serial` in the cnijbe2 url corresponds to the MAC address of the printer.

## IPP Everywhere

For recent Canon printers, like the G7000 series, it can be hard to find a valid driver. However, it is possible to use a driverless installation using IPP Everywhere.

If you have installed avahi, CUPS should be able to detect your printer automatically.

However, if it fails, you can always enter your printer settings manually. In CUPS web interface select `Internet Printing Protocol (ipp)` and enter the IPP URL of the printer. Then at the driver selection screen select`Generic > {current_make_and_model} - IPP Everywhere ™`.

For the G7000 series the IPP URL is `ipp://<printer_ip>` or `ipps://<printer_ip>`.
