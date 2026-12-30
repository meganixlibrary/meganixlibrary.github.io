---
title: "CUPS/Printer-specific problems: Brother"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CUPS/Printer-specific_problems#Brother"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 886201
updated: "2026-09-25"
part_of: "CUPS/Printer-specific_problems.md"
---

# CUPS/Printer-specific problems: Brother

> **Note:** Some printer models can be found in several entries because there are several packages or drivers for them.

Drivers for several models:

| Printers | Driver/filter | Notes |
|---|---|---|
| DCP-1510 series (DCP-1510, DCP-1510r, DCP-1511, DCP-1512, DCP-1512r, DCP-1518) | [brother-dcp1510](https://aur.archlinux.org/packages/brother-dcp1510/) (AUR) |  |
| DCP-7010, DCP-7020, DCP-7025, DCP-8060, DCP-8065DN, FAX-2820, FAX-2920, HL-2030, HL-2040, HL-2070N, HL-5240, HL-5250DN, HL-5270DN, HL-5280DW, MFC-7220, MFC-7225N, MFC-7420, MFC-7820N, MFC-8460N, MFC-8660DN, MFC-8860DN, MFC-8870DW | [brother-cups-wrapper-laser](https://aur.archlinux.org/packages/brother-cups-wrapper-laser/) (AUR) |  |
| HL-4040CN, HL-4040CDN, HL-4050CDN, HL-4070CDW, MFC-9440CN, MFC-9450CDN, MFC-9840CDW, DCP-9040CN, DCP-9042CDN, DCP-9045CDN | [brother-cups-wrapper-ac](https://aur.archlinux.org/packages/brother-cups-wrapper-ac/) (AUR) |  |
| DCP-1510 series, DCP-1600 series, DCP-7030, DCP-7040, DCP-7055, DCP-7055W, DCP-7060D, DCP-7065DN, DCP-7080, DCP-L2500D series, DCP-L2520D series, DCP-L2540DW series, HL-1110 series, HL-1200 series, HL-2030 series, HL-2140 series, HL-2220 series, HL-2270DW series, HL-5030 series, HL-L2300D series, HL-L2320D series, HL-L2340D series, HL-L2360D series, MFC-1910W, MFC-1919NW, MFC-7240, MFC-7360N, MFC-7365DN, MFC-7840W, Lenovo M7605D | [brlaser](https://aur.archlinux.org/packages/brlaser/) (AUR)<br>[brlaser-git](https://aur.archlinux.org/packages/brlaser-git/) (AUR) | Unofficial driver, may be compatible with more models |

Drivers for one model:

| Printer | Driver/filter | Notes |
|---|---|---|
| DCP-135C | [brother-dcp135c](https://aur.archlinux.org/packages/brother-dcp135c/) (AUR) |  |
| DCP-150C | [brother-dcp150c](https://aur.archlinux.org/packages/brother-dcp150c/) (AUR) |  |
| DCP-150C | [brother-dcp150c](https://aur.archlinux.org/packages/brother-dcp150c/) (AUR) |  |
| DCP-195C | [brother-dcp195c](https://aur.archlinux.org/packages/brother-dcp195c/) (AUR) |  |
| DCP-2550DW | [brother-dcp-l2550dw](https://aur.archlinux.org/packages/brother-dcp-l2550dw/) (AUR) |  |
| DCP-B7500D | [brother-dcpb7500d](https://aur.archlinux.org/packages/brother-dcpb7500d/) (AUR) |  |
| DCP-L3550CDW | [brother-dcpl3550cdw](https://aur.archlinux.org/packages/brother-dcpl3550cdw/) (AUR) | Use IPP driver as described [here](https://aur.archlinux.org/packages/brother-dcpl3550cdw/#comment-728480) and [here](https://www.printerforums.net/threads/brother-dcp-l3550cdw.68978/). |
| DCP-7020 | [foomatic](../../CUPS.md#foomatic) | Or Brother's driver. |
| DCP-7030 | [brother-dcp7030](https://aur.archlinux.org/packages/brother-dcp7030/) (AUR) |  |
| DCP-7065DN | [brother-dcp7065dn](https://aur.archlinux.org/packages/brother-dcp7065dn/) (AUR) |  |
| DCP-7090DW | [brother-dcp7090dw](https://aur.archlinux.org/packages/brother-dcp7090dw/) (AUR) |  |
| DCP-9020CDW | [brother-dcp-9020cdw](https://aur.archlinux.org/packages/brother-dcp-9020cdw/) (AUR) |  |
| DCP-9022CDW | [brother-dcp-9022cdw](https://aur.archlinux.org/packages/brother-dcp-9022cdw/) (AUR) |  |
| DCP-J515W | [brother-dcp-j515w](https://aur.archlinux.org/packages/brother-dcp-j515w/) (AUR) |  |
| DCP-J4110DW | [brother-dcpj4110dw](https://aur.archlinux.org/packages/brother-dcpj4110dw/) (AUR) |  |
| DCP-J925DW | [brother-dcpj925dw](https://aur.archlinux.org/packages/brother-dcpj925dw/) (AUR) | Use the `socket` protocol as described in [#Network printers](brother.md#network-printers). I need to restart the printer first, after trying to use ipp-protocol instead of socket. |
| DCP-J1200W | [brother-dcpj1200w](https://aur.archlinux.org/packages/brother-dcpj1200w/) (AUR) | "DCPJ1200W" is added automatically to cups when installing this aur package. multilib not required. SANE drivers for this model: [brscan5](https://aur.archlinux.org/packages/brscan5/) (AUR) |
| DCP-L2500D | [brother-dcp-l2500d](https://aur.archlinux.org/packages/brother-dcp-l2500d/) (AUR) | Better support for printer capabilities than [brlaser](https://aur.archlinux.org/packages/brlaser/) (AUR) |
| DCP-T430W | [brother-dcp-t430w-bin](https://aur.archlinux.org/packages/brother-dcp-t430w-bin/) (AUR) |  |
| DCP-T735DW | [brother-dcpt735dw](https://aur.archlinux.org/packages/brother-dcpt735dw/) (AUR) |  |
| FAX-2820 | [brother-cups-wrapper-laser](https://aur.archlinux.org/packages/brother-cups-wrapper-laser/) (AUR) |  |
| FAX-2840 | [brother-fax2840](https://aur.archlinux.org/packages/brother-fax2840/) (AUR) | Or [foomatic](../../CUPS.md#foomatic) - works mostly with `hpijs-pcl5e.ppd`. Same as the HL-2170W. |
| FAX-2940 | [brother-fax2940](https://aur.archlinux.org/packages/brother-fax2940/) (AUR) |  |
| HL-1110 | [brlaser-git](https://aur.archlinux.org/packages/brlaser-git/) (AUR) | Tested and it works |
| HL-2030 | [foomatic](../../CUPS.md#foomatic) | Or [brother-hl2030](https://aur.archlinux.org/packages/brother-hl2030/) (AUR) |
| HL-2035 | [foomatic](../../CUPS.md#foomatic) | Should be compatible with any drivers for the HL-2030. |
| HL-2040 | [foomatic](../../CUPS.md#foomatic) | Or [brother-hl2040](https://aur.archlinux.org/packages/brother-hl2040/) (AUR) |
| HL-2130 | [foomatic](../../CUPS.md#foomatic) (using the HL-2140 driver) | Or [hplip](https://archlinux.org/packages/?name=hplip) |
| HL-2135W | [brother-brgenml1](https://aur.archlinux.org/packages/brother-brgenml1/) (AUR) |  |
| HL-2140 | [foomatic](../../CUPS.md#foomatic) | Or [brother-hl2140](https://aur.archlinux.org/packages/brother-hl2140/) (AUR) |
| HL-2170W | [foomatic](../../CUPS.md#foomatic) | Or Brother's driver. |
| HL-2230 | [foomatic](../../CUPS.md#foomatic) | Same as HL-2170W. Select HL-2170W as the driver in CUPS admin when adding a printer. |
| HL-2250DN | [brother-brgenml1](https://aur.archlinux.org/packages/brother-brgenml1/) (AUR) | [brother-hl2250dn](https://aur.archlinux.org/packages/brother-hl2250dn/) (AUR) is broken? |
| HL-2270DW | [brother-hl2270dw](https://aur.archlinux.org/packages/brother-hl2270dw/) (AUR) |  |
| HL-2280DW | [brother-hl2280dw](https://aur.archlinux.org/packages/brother-hl2280dw/) (AUR) |  |
| HL-3045CN | Install Brother's driver or [brother-hl3040cn](https://aur.archlinux.org/packages/brother-hl3040cn/) (AUR). |  |
| HL-3140CW | [brother-hl3140cw](https://aur.archlinux.org/packages/brother-hl3140cw/) (AUR) | Use IPP and Brother's driver to avoid page-shrinking and endless blank printouts |
| HL-3150CDW | [brother-hl3150cdw](https://aur.archlinux.org/packages/brother-hl3150cdw/) (AUR) |  |
| HL-3170CDW | [brother-hl3170cdw](https://aur.archlinux.org/packages/brother-hl3170cdw/) (AUR) |  |
| HL-4150CDN | [brother-hl4150cdn](https://aur.archlinux.org/packages/brother-hl4150cdn/) (AUR) |  |
| HL-5140 | [foomatic](../../CUPS.md#foomatic) | Or Brother's driver. |
| HL-5340 | [foomatic](../../CUPS.md#foomatic) | Using the *Generic PCL 6/PCL XL Printer - CUPS+Gutenprint* ([gutenprint](https://archlinux.org/packages/?name=gutenprint) and [foomatic-db-gutenprint-ppds](https://archlinux.org/packages/?name=foomatic-db-gutenprint-ppds)). Or Brother's driver, which may result in failed prints with postscript errors. |
| HL-L2300D | [brother-hll2300d](https://aur.archlinux.org/packages/brother-hll2300d/) (AUR) | [brlaser-git](https://aur.archlinux.org/packages/brlaser-git/) (AUR) works better. Using the brother driver, only defaults are honored and print-specific settings are ignored. |
| HL-L2340DW | [brother-hll2340dw](https://aur.archlinux.org/packages/brother-hll2340dw/) (AUR) |  |
| HL-L2350DW | [brother-hll2350dw](https://aur.archlinux.org/packages/brother-hll2350dw/) (AUR) |  |
| HL-L2360DN | [brother-hll2360d](https://aur.archlinux.org/packages/brother-hll2360d/) (AUR) | Or [brlaser-git](https://aur.archlinux.org/packages/brlaser-git/) (AUR) |
| HL-L2360DW | [brother-hll2360d](https://aur.archlinux.org/packages/brother-hll2360d/) (AUR) | [brlaser-git](https://aur.archlinux.org/packages/brlaser-git/) (AUR) should works. |
| HL-L2365DW | [brother-hll2360d](https://aur.archlinux.org/packages/brother-hll2360d/) (AUR) | [brlaser-git](https://aur.archlinux.org/packages/brlaser-git/) (AUR) should works. |
| HL-L2380DW | [brother-hll2380dw](https://aur.archlinux.org/packages/brother-hll2380dw/) (AUR) |  |
| HL-L2390DW | Arch-provided Brother Driver | Choose the `ipp` Driverless Brother Printer that appears on the list of [#Network printers](brother.md#network-printers). |
| HL-L2395DW | [brother-hll2395dw](https://aur.archlinux.org/packages/brother-hll2395dw/) (AUR) | Use the `socket` protocol as described in [#Network printers](brother.md#network-printers) |
| HL-L3230CDW | [brother-hll3230cdw](https://aur.archlinux.org/packages/brother-hll3230cdw/) (AUR) | Or <https://github.com/splitbrain/archlinux-brother-hll3230cdw> |
| HL-L3270CDW | [brother-hll3270cdw](https://aur.archlinux.org/packages/brother-hll3270cdw/) (AUR) | Use the `lpd` protocol as described in [#Network printers](brother.md#network-printers). |
| HL-L5100DN | HP LaserJet Foomatic driver | This model will emulate a HP LaserJet. Use the `lpd` protocol as described in [#Network printers](brother.md#network-printers). |
| HL-L8360CDW | [brother-hll8360cdw-cups-bin](https://aur.archlinux.org/packages/brother-hll8360cdw-cups-bin/) (AUR) |  |
| MFC-420CN | [brother-mfc-420cn](https://aur.archlinux.org/packages/brother-mfc-420cn/) (AUR) |  |
| MFC-440CN | [brother-mfc-440cn](https://aur.archlinux.org/packages/brother-mfc-440cn/) (AUR) |  |
| MFC-7360N | [brother-mfc7360n](https://aur.archlinux.org/packages/brother-mfc7360n/) (AUR) | Or [brlaser-git](https://aur.archlinux.org/packages/brlaser-git/) (AUR) |
| MFC-7460DN | [Gutenprint](../../CUPS.md#gutenprint) | Use the *Generic PCL 6 Printer wide margin - CUPS+Gutenprint* driver, with address `ipp://hostname-or-ip/pcl_p1`. |
| MFC-7840W | [brother-mfc-7840w](https://aur.archlinux.org/packages/brother-mfc-7840w/) (AUR) | Or [brlaser-git](https://aur.archlinux.org/packages/brlaser-git/) (AUR) |
| MFC-9320CW | Install Brother's driver. |  |
| MFC-9332CDW | [brother-mfc-9332cdw](https://aur.archlinux.org/packages/brother-mfc-9332cdw/) (AUR) |  |
| MFC-9840CDW | [foomatic](../../CUPS.md#foomatic) | Or Brother's driver. This printer also works with the generic PCL-6 driver from the [gutenprint](https://archlinux.org/packages/?name=gutenprint) package. Use **pcl_p1** for the printer's address when using the PCL-6 driver. |
| MFC-J1300DW | [brother-mfc-j1300dw](https://aur.archlinux.org/packages/brother-mfc-j1300dw/) (AUR) | Use the `ipp` protocol as described in [#Network printers](brother.md#network-printers). |
| MFC-J3540DW | [brother-mfc-j3540dw](https://aur.archlinux.org/packages/brother-mfc-j3540dw/) (AUR) |  |
| MFC-J435W | [brother-mfc-j435w](https://aur.archlinux.org/packages/brother-mfc-j435w/) (AUR) | Use `lpd://[printer_addr]/BINARY_P1` or `http://[printer_addr]/POSTSCRIPT_P1` as described in the comments section of the AUR package page. |
| MFC-J470DW | [brother-mfc-j470dw](https://aur.archlinux.org/packages/brother-mfc-j470dw/) (AUR) | Use the `ipp` protocol as described in [#Network printers](brother.md#network-printers). |
| MFC-J4710DW | [brother-mfc-j4710dw](https://aur.archlinux.org/packages/brother-mfc-j4710dw/) (AUR) |  |
| MFC-J480DW | [brother-mfc-j480dw](https://aur.archlinux.org/packages/brother-mfc-j480dw/) (AUR) | Use the `ipp` protocol as described in [#Network printers](brother.md#network-printers). |
| MFC-J5520DW | [brother-mfc-j5520dw](https://aur.archlinux.org/packages/brother-mfc-j5520dw/) (AUR) |  |
| MFC-J5845DW | [brother-mfc-j5845dw](https://aur.archlinux.org/packages/brother-mfc-j5845dw/) (AUR) | Use the `ipp` protocol as described in [#Network printers](brother.md#network-printers). |
| MFC-J5910DW | [brother-mfc-j5910dw](https://aur.archlinux.org/packages/brother-mfc-j5910dw/) (AUR) |  |
| MFC-J650DW | Install Brother's driver. |  |
| MFC-J6520DW | [brother-mfc-j6520dw](https://aur.archlinux.org/packages/brother-mfc-j6520dw/) (AUR) | Use the `ipp` protocol as described in [#Network printers](brother.md#network-printers) |
| MFC-J885DW | [brother-mfc-j885dw](https://aur.archlinux.org/packages/brother-mfc-j885dw/) (AUR) |  |
| MFC-J985DW | [brother-mfc-j985dw](https://aur.archlinux.org/packages/brother-mfc-j985dw/) (AUR) |  |
| MFC-L2700DN | [brother-mfc-l2700dn](https://aur.archlinux.org/packages/brother-mfc-l2700dn/) (AUR) | Please look also at the comments section of the AUR package page. |
| MFC-L2700DW | [brother-mfc-l2700dw](https://aur.archlinux.org/packages/brother-mfc-l2700dw/) (AUR) | Please look also at the comments section of the AUR package page. |
| MFC-L2710DN | [brother-mfc-l2700dn](https://aur.archlinux.org/packages/brother-mfc-l2700dn/) (AUR) | Use the `ipp` protocol as described in [#Network printers](brother.md#network-printers). |
| MFC-L2710DW | [brother-mfc-l2710dw](https://aur.archlinux.org/packages/brother-mfc-l2710dw/) (AUR) | Use the `lpd` protocol as described in [#Network printers](brother.md#network-printers). |
| MFC-L2720DW | [brother-mfc-l2720dw](https://aur.archlinux.org/packages/brother-mfc-l2720dw/) (AUR) | Please look also at the comments section of the AUR package page. |
| MFC-L2730DW | [brother-mfc-l2730dw](https://aur.archlinux.org/packages/brother-mfc-l2730dw/) (AUR) | Please look also at the comments section of the AUR package page. |
| MFC-L2740DW | [brother-mfc-l2740dw](https://aur.archlinux.org/packages/brother-mfc-l2740dw/) (AUR) | Please look also at the comments section of the AUR package page. |
| MFC-L2750DW | [brother-mfc-l2750dw](https://aur.archlinux.org/packages/brother-mfc-l2750dw/) (AUR) | Please look also at the comments section of the AUR package page. |
| MFC-L3770CDW | [brother-mfc-l3770cdw](https://aur.archlinux.org/packages/brother-mfc-l3770cdw/) (AUR) | Please look also at the comments section of the AUR package page. |
| MFC-L5800DW | [brother-mfc-l5750dw](https://aur.archlinux.org/packages/brother-mfc-l5750dw/) (AUR) |  |
| MFC-L8390CDW | [brother-mfc-l8390cdw](https://aur.archlinux.org/packages/brother-mfc-l8390cdw/) (AUR) |  |
| MFC-L8600CDW | [brother-mfc-l8600cdw](https://aur.archlinux.org/packages/brother-mfc-l8600cdw/) (AUR) | Please follow the instructions on the AUR page. |
| QL-500 | [brother-ql500](https://aur.archlinux.org/packages/brother-ql500/) (AUR) |  |
| QL-570 | [brother-ql570](https://aur.archlinux.org/packages/brother-ql570/) (AUR) |  |
| QL-580N | [brother-ql580n](https://aur.archlinux.org/packages/brother-ql580n/) (AUR) |  |
| QL-650TD | [brother-ql650td](https://aur.archlinux.org/packages/brother-ql650td/) (AUR) |  |
| QL-700 | [brother-ql700](https://aur.archlinux.org/packages/brother-ql700/) (AUR) |  |
| QL-710W | [brother-ql710w](https://aur.archlinux.org/packages/brother-ql710w/) (AUR) |  |
| QL-720NW | [brother-ql720nw](https://aur.archlinux.org/packages/brother-ql720nw/) (AUR) |  |
| QL-1050 | [brother-ql1050](https://aur.archlinux.org/packages/brother-ql1050/) (AUR) |  |
| QL-1050N | [brother-ql1050n](https://aur.archlinux.org/packages/brother-ql1050n/) (AUR) |  |
| QL-1060 | [brother-ql1060n](https://aur.archlinux.org/packages/brother-ql1060n/) (AUR) |  |
| QL-1110NWB | [brother-ql1110nwb](https://aur.archlinux.org/packages/brother-ql1110nwb/) (AUR) |  |
| TD-2020 | [brother-td2020](https://aur.archlinux.org/packages/brother-td2020/) (AUR) |  |
| TD-2120N | [brother-td2120n](https://aur.archlinux.org/packages/brother-td2120n/) (AUR) |  |
| TD-2130N | [brother-td2130n](https://aur.archlinux.org/packages/brother-td2130n/) (AUR) |  |
| TD-4000 | [brother-td4000](https://aur.archlinux.org/packages/brother-td4000/) (AUR) |  |
| TD-4100N | [brother-td4100n](https://aur.archlinux.org/packages/brother-td4100n/) (AUR) |  |
| **Printer** | **Driver/filter** | **Notes** |

## Network printers

For network printers, use `ipp://printer_ip/ipp/port1` as printer address. For some older printers, this might not work. If not, try `lpd://printer_ip/BINARY_P1` instead.

Some printers use the socket protocol. For these printers, use `socket://printer_ip:9100`. For http, use `http://printer_ip/POSTSCRIPT_P1`.

## Custom drivers

Brother provides custom drivers on their website, either in source tarball, rpm, or deb form. [Packaging Brother printer drivers](../../Packaging_Brother_printer_drivers.md) covers creating [PKGBUILDs](https://wiki.archlinux.org/title/PKGBUILD) from the existing RPM packages.

> **Note:** The source packages might be a better alternative to the rpm packages, provided they contain all the needed files.

### Manually installing from the RPM packages

[Install](../../Help/Reading.md#installation-of-packages) the [rpmextract](https://archlinux.org/packages/?name=rpmextract) package, and extract both rpm packages using `rpmextract.sh`. Extracting both files will create a var and a usr directory - move the contents of both directories into the corresponding root directories.

Run the cups wrapper file in `/usr/local/Brother/cupswrapper`. This should automatically install and configure your brother printer.

For some of the drivers 32 bit libraries may need to be installed from [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib).

## Updating the firmware

### Network printers

[Install](../../Help/Reading.md#installation-of-packages) [net-snmp](https://archlinux.org/packages/?name=net-snmp) and run:

```
$ snmpwalk -c public $PRINTER_IP | grep -A 1 3.6.1.4.1.2435.2.4.3.99.3.1.6.1.2
```

Or alternatively:

```
$ snmpwalk -v 2c -c public 192.168.23.11 iso.3.6.1.4.1.2435.2.4.3.99.3.1.6.1.2
```

At this point, you will have the relevant data to get a valid firmware download link from Brother. The file should look similar to the one below:

`request.xml`
```
 <REQUESTINFO>
    <FIRMUPDATETOOLINFO>
        <FIRMCATEGORY>MAIN</FIRMCATEGORY>
        <OS>LINUX</OS>
        <INSPECTMODE>1</INSPECTMODE>
    </FIRMUPDATETOOLINFO>
 
    <FIRMUPDATEINFO>
        <MODELINFO>
            <SELIALNO></SELIALNO>
            <NAME>MFC-9330CDW</NAME>
            <SPEC>0401</SPEC>
            <DRIVER></DRIVER>
            <FIRMINFO>
                <FIRM>
                    <ID>MAIN</ID>
                    <VERSION>R1506121801:4504</VERSION>
                </FIRM>
                <FIRM>
                    <ID>SUB1</ID>
                    <VERSION>1.07</VERSION>
                </FIRM>
                <FIRM>
                    <ID>SUB2</ID>
                    <VERSION>L1505291600</VERSION>
                </FIRM>
            </FIRMINFO>
        </MODELINFO>
        <DRIVERCNT>1</DRIVERCNT>
        <LOGNO>2</LOGNO>
        <ERRBIT></ERRBIT>
        <NEEDRESPONSE>1</NEEDRESPONSE>
    </FIRMUPDATEINFO>
 </REQUESTINFO>
```

Post this file to Brother:

```
$ curl -X POST -d @request.xml https://firmverup.brother.co.jp/kne_bh7_update_nt_ssl/ifax2.asmx/fileUpdate -H "Content-Type:text/xml" > response.xml
```

In `response.xml` you will find a `<PATH>` tag that contains the firmware download URL. Next, download the firmware, push it to the printer, and let the printer process it. Before that is done, change the Admin password to something known, it will be used as the user to log into the FTP site (VERY bad practice, do not do this).

```
$ wget https://web.archive.org/web/20210515183359/http://update-akamai.brother.co.jp/CS/LZ4266_W.djf
$ ftp $PRINTER_IP|
ftp> bin
ftp> hash
ftp> send LZ4266_W.djf
ftp> bye
```

With that, the printer will restart, and the latest firmware will be installed and (hopefully) your printing woes will be solved.

### USB connected printers

> **Note:** Should also work for network printers with USB connection.

Disconnect printer USB cable. On powered on printer enter *Maintenance mode* by pressing **Menu**, then **Start**, LCD should blank out for 1-2 seconds, and during that time, when LCD is blank, press **+** button four times. Now enter code **77** using numpad or **+ / -** buttons. This should print maintenance information. Now go back to main screen of the mode by pressing **Stop** button, on 16x2 LCDs it should look like this: ▮▮MAINTENANCE▮▮▮

To get proper firmware file You'll need to craft `request.xml` file similar to the one for network printers. Use information from maintenance printout to fill mandatory tags, for `NAME` use model name (i.e. "DCP-L2500D series"), for `SPEC` use country code (i.e. "1004") and for `DRIVER` repeat the model name. This is a crafted file for DCP-L2500D printer:

`request.xml`
```
 <REQUESTINFO>
    <FIRMUPDATETOOLINFO>
        <FIRMCATEGORY>MAIN</FIRMCATEGORY>
        <OS>LINUX</OS>
        <INSPECTMODE>null</INSPECTMODE>
    </FIRMUPDATETOOLINFO>
 
    <FIRMUPDATEINFO>
        <MODELINFO>
            <SELIALNO></SELIALNO>
            <NAME>DCP-L2500D series</NAME>
            <SPEC>1004</SPEC>
            <DRIVER>DCP-L2500D series</DRIVER>
            <FIRMINFO>
                <FIRM>
                    <ID>MAIN</ID>
                    <VERSION>B0000000000</VERSION>
                </FIRM>
            </FIRMINFO>
        </MODELINFO>
        <DRIVERCNT>1</DRIVERCNT>
        <LOGNO>2</LOGNO>
        <ERRBIT></ERRBIT>
        <NEEDRESPONSE>1</NEEDRESPONSE>
    </FIRMUPDATEINFO>
 </REQUESTINFO>
```

Post this file to Brother:

```
$ curl -X POST -d @request.xml https://firmverup.brother.co.jp/kne_bh7_update_nt_ssl/ifax2.asmx/fileUpdate -H "Content-Type:text/xml" > response.xml
```

In `response.xml` you will find a `<PATH>` tag that contains the firmware download URL. Next, download the firmware and connect PC with the printer (still in maintenance mode) using USB cable. PC should report in kernel log different USB product ID, i.e. for DCP-L2500D it was `0152` instead of usual `0321`, and a generic serial number string like `B01234567890`. Now push the firmware to the printer `/dev/usb/lpX`, where `X` is a number of Your printer. Example command flow for DCP-L2500D:

```
$ wget http://update-akamai.brother.co.jp/CS/LZ5100_E.djf
# cat LZ5100_E.djf > /dev/usb/lp0
```

On LCD You should see now information about firmware updating. After update printer will automatically reboot to normal state with new firmware version in place.

## IPP-over-USB

You might experience some trouble while using the USB port on certain models.

Brother provides a shell script to create udev rules to prevent the use of IPP-over-USB. This might solve USB printing problems but means that you need to use the legacy LPR driver. See the [FAQ article](https://support.brother.com/g/b/faqend.aspx?c=us_ot&lang=en&prod=mfcl9570cdw_us_eu_as&faqid=faq00100729_000).
