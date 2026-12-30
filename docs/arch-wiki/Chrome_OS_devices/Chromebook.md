---
title: "Chrome OS devices/Chromebook"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Chrome_OS_devices/Chromebook"
license: "GFDL-1.3-or-later"
categories: ["Chrome OS devices"]
revision: 867971
updated: "2026-03-02"
---

# Chrome OS devices/Chromebook

The first generation of Chromebooks: Google Cr-48, Samsung Series 5 500 and Acer AC700 use [Insyde H2O firmware](https://www.chromium.org/chromium-os/developer-library/reference/development/developer-information-for-chrome-os-devices/h2c-firmware/) and not Coreboot firmware. There are three approaches how to install Arch Linux on these devices:

- Flash a custom H2C firmware (only available for Google Cr-48) and install Arch as on any other UEFI laptop.
- Take the ChrUbuntu approach which uses the Chrome OS kernel and modules.
- Build and sign your own kernel, see [\[1\]](https://plus.google.com/+OlofJohansson/posts/34PYU79eUqP).

## Hardware comparisons

> **Warning:** The availability of SeaBIOS does not promise device compatibility for Linux or that the pre-installed SeaBIOS works properly. Before purchasing a device visit its page on the ArchWiki and look for Linux users' posts about that model.

For a more extensive list, please have a look at the one maintained by the [Chultrabook community](https://docs.chrultrabook.com/docs/devices.html).

| Chromebook Models |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|
| **Available** | **Brand** | **Model** | **Processor** | **RAM** | **Storage** | **Upgradable** | **Screen** | **Resolution** | **SeaBIOS** | **Remarks** |
| Dec 2010 | Google | Cr-48 | Intel Atom N455 | 2GB<br>DDR3 | 16GB SSD | mSATA | 12.1 in<br>(30.7 cm) | 1280x800<br>(16:10) | Unavailable for<br>1st generation | [Custom H2C firmware available](https://web.archive.org/web/20180720194838/http://cr-48.wikispaces.com/Flash+BIOS) |
| Jun 2011 | Samsung | Series 5<br>XE500C21 | Intel Atom N570 | 2GB<br>DDR3 | 16GB SSD | mSATA | 12.1 in<br>(30.7 cm) | 1280x800<br>(16:10) | Unavailable for<br>1st generation |  |
| Jul 2011 | Acer | AC700 | Intel Atom N570 | 2GB<br>DDR3 | 16GB SSD | mSATA<br>Mini | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Unavailable for<br>1st generation |  |
| May 2012 | Samsung | Series 5<br>XE550C22 | Intel Celeron 867<br>Intel Core i5 2467M | 4GB<br>DDR3 | 16GB SSD | mSATA | 12.1 in<br>(30.7 cm) | 1280x800<br>(16:10) | In custom<br>firmware only | Custom firmware<br>available |
| Nov 2012 | Acer | C710 | Intel Celeron 847<br>Intel Celeron 1007U | 2-4GB<br>DDR3 | 320GB HDD<br>16GB SSD | SATA<br>2.5" 7,9.5mm | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | In custom<br>firmware only | Custom firmware<br>available |
| Feb 2013 | HP | Pavilion 14<br>Chromebook | Intel Celeron 847 | 2-4GB<br>DDR3 | 320GB HDD<br>16GB SSD | SATA<br>2.5" 7,9.5mm | 14 in<br>(35.6 cm) | 1366x768<br>(16:9) | In custom<br>firmware only | Custom firmware<br>available |
| Feb 2013 | Lenovo | ThinkPad X131e<br>Chromebook | Intel Celeron 1007U | 4GB<br>DDR3 | 16GB SSD | mSATA | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | In custom<br>firmware only | Custom firmware<br>available |
| Feb 2013 | Google | Chromebook<br>Pixel | Intel Core i5 3427U | 4GB<br>DDR3 | 32GB iSSD<br>64GB iSSD | No | 12.85 in<br>(32.6 cm) | 2560x1700<br>(3:2) | Yes | Custom firmware<br>available |
| Nov 2013 | HP | [Chromebook 14](../HP_Chromebook_14.md) | Intel Celeron 2955U | 2GB DDR3<br>4GB DDR3 | 16GB SSD<br>32GB SSD | 42mm M.2<br>NGFF | 14 in<br>( 35.6 cm) | 1366x768<br>(16:9) | Yes | Custom firmware<br>available |
| Nov 2013 | Acer | [C720/C720P Chromebook](../Acer_C720_Chromebook.md) | Intel Celeron 2955U<br>Intel Core i3-4005U | 2GB DDR3<br>4GB DDR3 | 16GB SSD<br>32GB SSD | 42mm M.2<br>NGFF | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Yes | Custom firmware<br>available |
| Jan 2014 | Toshiba | CB30/CB35<br>Chromebook | Intel Celeron 2955U | 2GB DDR3 | 16GB eMMC | No | 13.3 in<br>(33.8 cm) | 1366x768<br>(16:9) | Yes | Custom firmware<br>available |
| Apr 2014 | Dell | [Chromebook 11](../Dell_Chromebook_11.md) | Intel Celeron 2955U<br>Intel Core i3-4005U | 2GB DDR3<br>4GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires stock<br>SeaBIOS patching | Custom firmware<br>available |
| Jun 2014 | Lenovo | N20/N20P<br>Chromebook | Intel BayTrail-M N2830 | 2GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Jun 2014 | Asus | Chromebook<br>C200/C300 | Intel BayTrail-M N2830 | 2GB DDR3<br>4GB DDR3 | 16GB eMMC<br>32GB eMMC | No | 11.6 in<br>(29.5 cm)<br>13.3 in<br>(33.8 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Jun 2014 | Lenovo | ThinkPad 11e<br>Chromebook | Intel BayTrail-M N2930 | 4GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Jun 2014 | Lenovo | ThinkPad Yoga 11e<br>Chromebook | Intel BayTrail-M N2930 | 4GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Jul 2014 | HEXA | Chromebook Pi | Intel BayTrail-M N2830 | 4GB DDR3 | 32GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | No | Custom firmware<br>available |
| Sep 2014 | Toshiba | CB30/CB35<br>Chromebook 2 | Intel BayTrail-M N2840 | 2GB DDR3<br>4GB DDR3 | 16GB eMMC | No | 13.3 in<br>(33.8 cm) | 1366x768<br>(16:9)<br>1920x1080<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Sep 2014 | Acer | CB3-111<br>Chromebook 11 | Intel BayTrail-M N2830 | 2GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Oct 2014 | Acer | C730<br>Chromebook 11 | Intel BayTrail-M N2840 | 2GB DDR3<br>4GB DDR3 | 16GB eMMC<br>32GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Oct 2014 | HP | Chromebook 11<br>G3 | Intel BayTrail-M N2840 | 2GB DDR3<br>4GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Oct 2014 | Samsung | Chromebook 2<br>XE500C12 | Intel BayTrail-M N2840 | 2GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Feb 2015 | Dell | Chromebook 11<br>3120 | Intel BayTrail-M N2840 | 2GB DDR3<br>4GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Feb 2015 | Acer | C740 (EDU)<br>Chromebook 11 | Intel Celeron 3205U<br>Intel Core i3-5005U | 2GB DDR3<br>4GB DDR3 | 16GB SSD<br>32GB SSD | 42mm M.2<br>NGFF | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Feb 2015 | Acer | CB5-571<br>Chromebook 15 | Intel Celeron 3205U<br>Intel Core i3-5005U | 2GB DDR3<br>4GB DDR3 | 16GB<br>32GB | 42mm M.2<br>NGFF | 15.6 in<br>(39.6 cm) | 1366x768<br>(16:9)<br>1920x1080<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Mar 2015 | Acer | C910 (EDU)<br>Chromebook 15 | Intel Celeron 3205U<br>Intel Core i3-5005U<br>Intel Core i5-5200U | 4GB DDR3 | 16GB SSD<br>32GB SSD | [42mm M.2 NGFF](https://www.reddit.com/r/chromeos/comments/3asc4f/no_physical_differences_beteen_acer_chromebook/) | 15.6 in<br>(39.6 cm) | 1366x768<br>(16:9)<br>1920x1080<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Mar 2015 | Google | [Chromebook Pixel 2](../Chromebook_Pixel_2.md) | Intel Core i5-5200U<br>Intel Core i7-5500U | 8GB DDR3<br>16GB DDR3 | 32GB<br>64GB | No | 12.85 in<br>(32.6 cm) | 2560x1700<br>(3:2) | Yes | Custom firmware<br>available |
| Mar 2015 | Lenovo | N21<br>Chromebook | Intel BayTrail-M N2840 | 2GB DDR3<br>4GB DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Jan 2016 | Acer | CB3-131-C8GZ<br>(Chromebook 11) | Intel BayTrail-M N2840 | 4GB<br>DDR3 | 16GB eMMC | No | 11.6 in<br>(29.5 cm) | 1366x768<br>(16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Jun 2016 | Lenovo | ThinkPad 13 Chromebook (sentry) | Intel Core i5-6300U (Skylake) | 8GB<br>LPDDR3 | 32GB eMMC | No | 13.3 in<br>(33.8 cm) | 1366x768 (16:9) | Requires writing<br>SeaBIOS | Custom firmware<br>available |
| Oct 2017 | Google | Pixelbook | Intel Core i5-7Y57<br>Intel Core i5-7Y57<br>Intel Core i7-7Y75 | 8GB DDR3<br>8GB DDR3<br>16GB DDR3 | 128GB<br>256GB<br>512GB | No | 12.3 in<br>(31.2 cm) | 2400x1600<br>(3:2) | Yes | Custom firmware<br>available |
| March 2018 | Acer | [Chromebook 11 (C732)](../Acer_Chromebook_11_(C732).md)<br>Astronaut | Intel Celeron N3450 | 4GB LPDDR4<br>8GB LPDDR4 | 32GB<br>64GB | No | 11.6 in<br>(29.5 cm) | 1366 x 768 (16:9) | Yes | Custom firmware<br>available |
| March 2020 | Lenovo | [IdeaPad Flex 5 13IML05 Chromebook](../Lenovo_IdeaPad_Flex_5_13IML05_Chromebook.md) | Intel Celeron 5205U<br>Intel Core i3-10110U<br>Intel Core i5-10210U | 4GB DDR4<br>8GB DDR4 | 32GB eMMC<br>64GB eMMC<br>128GB SSD<br>256GB SSD | ? | 13.3 in<br>(33.8 cm) | 1920 x 1080 (16:9) | ? | Custom firmware<br>available |
| September 2020 | Lenovo | [IdeaPad Flex 3 CB 11IGL05](../Lenovo_IdeaPad_Flex_3_CB_11IGL05_Chromebook.md) | Intel Celeron N4020 | 4GB LPDDR4-2400<br>8GB LPDDR4-2400 | 32GB eMMC<br>64GB eMMC<br>128GB SSD | ? | 11.6 in<br>(29.5 cm) | 1366 x 768 (16:9) | ? | Custom firmware<br>available |
| April 2021 | Lenovo | ThinkPad C13 Yoga | AMD Ryzen™ 7 3700C | 16GB Soldered DDR4-2400 | 256GB SSD | [80mm M.2 NGFF](https://psref.lenovo.com/Detail/ThinkPad/ThinkPad_C13_Yoga_Gen_1_Chromebook?M=20UX001TUS) | 13.3 in<br>(33.8 cm) | 1920 x 1080 (16:9) | Requires writing SeaBIOS | Custom firmware<br>available |
| August 2021 | Acer | Chromebook CX5500 | Intel Core i3-1115G4<br>Intel Core i5-1135G7<br>Intel Core i7-1165G7 | 8G LPDDR4<br>16G LPDDR4X | 128GB SSD<br>256GB SSD<br>512GB SSD | ? | 15.6 in<br>(39.6 cm) | 1920 x 1080 (16:9) | ? |  |
| October 2021 | Lenovo | Ideapad 3i Chrome 15IJL6 | Intel N4500 | 4G LPDDR4 | 64GB SSD | ? | 15.6 in<br>(39.6 cm) | 1920 x 1080 (16:9) | Requires writing SeaBIOS | Custom firmware<br>available |

## See also

- [Gallium OS hardware compatibility](https://wiki.galliumos.org/Hardware_Compatibility) for Chromebooks
