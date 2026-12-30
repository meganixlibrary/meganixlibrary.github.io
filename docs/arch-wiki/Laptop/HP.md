---
title: "Laptop/HP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/HP"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 887988
updated: "2026-10-15"
---

# Laptop/HP

[Acer](Acer.md) – [Apple](Apple.md) – [ASUS](ASUS.md) – [Dell](Dell.md) – [Framework](Framework.md) – HP – [IBM/Lenovo](Lenovo.md) – [MSI](MSI.md) – [Samsung](Samsung.md) – [Sony](Sony.md) – [Toshiba](Toshiba.md) – [Other](Other.md)

## Model list

### Compaq

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Presario F700 | 2009-04-07 | Yes | Yes | Yes | Yes | – | Yes | Hangs 20-30s when loading ACPI modules on battery power. Some hotkeys do not work. Need to turn `AutoAddDevices` to `false` in [Xorg](../Xorg.md) configuration to fix keyboard layout problems. |  |
| Presario CQ60-420ED | 2010-01-22 | Yes | Yes | Yes | Yes | – | Untested | Console framebuffer is a bit slow (using `vga=773`), wireless LED indicator flickers red and blue. |  |
| Compaq 6715S | 2012-01-05 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Compaq 6720S | 2011-03-19 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [Compaq 8510w](HP.md#compaq-8510w) | 2015-03-13 | Yes | Yes | Yes | Yes | – | Yes | FireWire: untested |  |

### EliteBook

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| EliteBook 2560p | 2018-11-02 | Yes | Yes | Yes | Yes | Yes | Untested | No: Fingerprint reader | As root, run `echo 1 > /sys/bus/pci/rescan` to recognize [smartcards](../Smartcards.md). |
| EliteBook 8460p | 2023-11-17 | Yes | Yes | Yes | Yes | Yes | Yes | No: Fingerprint reader | As root, run `echo 1 > /sys/bus/pci/rescan` to recognize [smartcards](../Smartcards.md). |
| [EliteBook 2570p](../HP_EliteBook_2570p.md) | 2021-02-13 | Yes | Yes | Yes | Yes | Yes | Yes |  | xHCI IRQ issues |
| [EliteBook 840 G1](../HP_EliteBook_840_G1.md) | 2019-10-12 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested |  |  |
| [EliteBook 850 G3](../HP_EliteBook_850_G3.md) | 2024-08-05 | Yes | Yes | Yes | Yes | Yes | Yes | No: Fingerprint reader |  |
| EliteBook 840 G8 | 2023-02-05 | Yes | Yes | Yes | Yes | Yes | Yes |  | Sometimes there is a significant battery drain of about 1-2% / hour while in suspend |
| [EliteBook 845 G9](HP.md#elitebook-u82-family-835-g9845-g9865-g9845-g10) | 2023-08-21 | Yes | Yes | – | Yes | Yes | Yes | Keyboard backlight only via hardware buttons | - For \<2022 BIOS:<br>  - For BIOS version 01.02.01, `hp_wmi` needs to be blacklisted to use Wi-Fi/Bluetooth.<br>  - `acpi.ec_no_wakeup=1` may be needed for suspend, hibernate does not work.<br>- HP EliteBook 835 G9/865 G9 is of the same family and probably has similar problem. |
| EliteBook 865 G11 | 2024-10-15 | Yes | Yes | – | Yes | Yes | Yes | Smart card reader, keyboard backlight, keyboard shortcuts, webcam, multitouch touchpad, microphone | NFC over I2C untested |
| Elitebook 8560w | 2016-09-13 | Yes | Yes | Yes | Yes | Yes | Partial: No sleep. | Untested | Use nvidiabl for backlight adjustments with [NVIDIA](../NVIDIA.md). |
| EliteBook 830 G5 | 2018-11-21 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint scanner: Untested |  |
| Elitebook x360 1030 g3 | 2025-04-09 | Yes | Yes | – | Yes | Yes | Yes | Camera is working. Fingerprint scanner is Unsupported, can be disabled in BIOS. See [here](https://gitlab.freedesktop.org/libfprint/libfprint/issues/118) and [here](https://github.com/nmikhailov/Validity90/issues/50) | Update bios according to [this page](https://gist.github.com/eNV25/c8001491dc0440656ff7b0ae18993ba1?permalink_comment_id=5533261#gistcomment-5533261) |
| [EliteBook x360 1030 G8](../HP_EliteBook_x360_1030_G8.md) | 2025-04-24 | Yes | Yes | – | Yes | Yes | Yes | Camera: yes<br>Touchscreen: yes<br>Pen: yes<br>NFC: no\*<br>WWAN: no\*<br>Fingerprint: no\* | \*See dedicated page |
| EliteBook x360 1040 G8 | 2025-10-23 | Yes | Yes | – | Yes | Yes | Untested | No: Fingerprint reader | Same fingerprint reader as EliteBook x360 1030 G8 |
| EliteBook 845 G7 | 2023-08-10 | Yes | Yes | – | Yes | Yes | Hibernation: Untested | Fingerprint scanner: Untested |  |
| [EliteBook X G2i](../HP_EliteBook_X_G2i.md) | 2026-08-13 | Yes | No\* | – | Yes | Yes | Yes | No: Webcam\* | Panther Lake. Fingerprint reader works. \*Internal speakers and webcam both need out-of-tree kernel changes. Resume from s2idle is delayed about ten seconds by the audio amplifiers, not by power management itself. See dedicated page |

### Envy

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ENVY 14 | 2012-03-04 | Yes | Yes | Yes | Yes | Untested | Untested |  |  |
| Envy 14-j106tx | 2016-07-22 | Yes | Partial | Yes | Yes | Untested | Untested |  |  |
| ENVY 17 | 2014-03-05 | Yes | Yes | Yes | Yes | Untested | Yes |  |  |
| [ENVY TouchSmart 17-j113tx](../HP_ENVY_TouchSmart_17-j113tx.md) | 2017-01-06 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ENVY x360 Convertible 15-cp0xxx | 2025-02-25 | Yes | Yes | – | Yes | Yes | Yes | No: Tablet Mode Detection\* | \*Orientation/Rotation detection works, but hinge angle does not. |
| ENVY 15-as010ur | 2016-12-05 | Yes | Yes | – | Yes | Yes | Hibernation: Untested | Card reader: Untested | Small problem with p2p [wpa_supplicant](https://archlinux.org/packages/?name=wpa_supplicant), possible solution: `p2p_disabled=1`.<br>Cannot set mute-key led light. |
| ENVY 15-ep0020ca (10M52UA) | 2020-09-09 | Yes | Yes | – | Yes | Untested | Untested | Untested | The model has two SSDs in RAID with enabled Intel RST. BIOS does not have an option to change RAID to AHCI. There is no way to install Linux on this model. |
| ENVY 13-ad140ng | 2018-11-21 | Yes | Yes\* | – | Yes | Yes | Untested |  | [hdajackretask](../Advanced_Linux_Sound_Architecture.md#reconfiguring-inputoutput-ports) should be used to enable the top speaker `0x14` override to *Internal Speaker*, `0x17` override to *Internal Speaker Back*<br>Cannot set mute-key led light. |
| ENVY 13-ag0009ng | 2025-10-13 | Yes | Yes\* | – | Yes | Yes | Untested | No: Tablet Mode Detection\* | [hdajackretask](../Advanced_Linux_Sound_Architecture.md#reconfiguring-inputoutput-ports) should be used to enable the top speaker `0x14` override to *Internal Speaker*, `0x17` override to *Internal Speaker Back*<br>Cannot set mute-key led light.<br>\*Orientation/Rotation detection works, but hinge angle does not. |
| Envy 13-ba1xxx | 2026-03-27 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint Scanner may only work in very few cases. | You may want to manually setup scripts+services for mute/mic mute LED usage. |
| ENVY m4-1015dx | 2021-12-03 | Yes | Yes | Yes | Untested | – | Yes |  | Use [hdajackretask](../Advanced_Linux_Sound_Architecture.md#reconfiguring-inputoutput-ports) to set pin `0x0d` and `0x0f` to *Internal speaker* and `0x10` to *Internal speaker (LFE)* |
| ENVY x360 15-dr1948nd/15-ed0985nd | 2021-01-15 | Yes | Yes | – | Yes | Yes | Yes |  | EFISTUB issues: forcibly sorts EFI boot entries by label length (long>short) |
| ENVY x360 15-ds0155ng | 2020-06-17 | Yes | Yes | – | Yes | Yes | No: Suspend | Fingerprint reader |  |
| ENVY x360 15-ds0004nf | 2023-12-24 | Yes | Yes | – | Yes | Yes | Hibernation: Untested | No: fingerprint reader | Cannot set mute-key led light. |
| Envy x360 13-ay0779ng | 2022-02-06 | Yes | Yes | Untested | Yes | Yes | Yes | Sensors |  |

### Other

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |  |
|---|---|---|---|---|---|---|---|---|---|---|
| TouchSmart tx2z | 2010-01-17 | Yes | Yes | Yes | Yes | Untested | Untested |  | Known successes with touchscreen and stylus in Ubuntu |  |
| 625 | 2011-08-26 | Yes | Yes | Yes | Yes | Untested | Yes |  |  |  |
| Stream 11-r004nf | 2017-02-03 | Yes | Yes | – | Yes | Yes | Yes |  |  |  |
| Stream 11-y008nf | 2017-08-24 | Yes | Yes | – | Yes | Yes | Hibernation: Untested | Card reader: Untested | Cannot set mute-key led light. |  |
| Omen 15 | 2020-01-26 | Yes | Yes | Yes | Yes | Yes | Yes | Omen button support can be enabled with a [kernel module](https://github.com/pelrun/hp-omen-linux-module) | HDMI and DP connected to NVIDIA card - run [X](../Xorg.md) on it to use video outputs: they do not seem to work on Wayland. |  |
| Notebook 14-cm0007la | 2020-04-26 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested | Brightness control: not working by default | Wi-Fi and Bluetooth requires GitHub drivers<br>INSANE battery discharge: use TLP and RyzenAdj |  |
| Notebook 17-bs511ng | 2020-11-01 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested |  | Fan blows constantly |  |
| [Omen 15-ek005na](../HP_Omen_15-ek005na.md) | 2021-03-25 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |  |
| Laptop 14-fq1021nr | 2021-11-13 | Yes | Yes | – | Yes | Yes | Partial\* | Card Reader: Untested | \*Suspend to RAM: broken; NVMe drive fails to resume. Workaround: boot with `iommu=soft amd_iommu=off`.<br>• Mute LED on `F6`: works as of kernel 6.13.7.<br>• UEFI entered by pressing `Esc`, allows toggling secure boot, allows EFI image selection. Note: all boot entries other than `$esp/EFI/Boot/bootx64.efi` are cleared on boot, but this can be worked around by placing the EFI image you want to boot at that location. |  |
| [Laptop 14-fq0xxx](../HP_Laptop_14-fq0xxx.md) | 2024-05-23 | Yes | Yes | – | Yes | Yes | Untested |  |  |  |
| Laptop 14-fq1025nr | 2022-02-26 | Yes | Yes\* | – | Yes | Yes | Yes |  | • Mute LED, Headphone Jack Detection Works.<br>• \* Headphone microphone sometimes is not detected.<br>• \* Dummy output still occurs after reboot but less frequent after later kernel versions |  |
| [Laptop 15s-eq1124nw](../HP_Laptop_15s-eq1124nw.md) | 2021-12-22 | Yes | Yes | – | Yes | Untested | Partial |  | Suspend to RAM: broken, needs hack mentioned on page.<br>Mute LED on `F6`: broken, stays off. |  |
| Laptop 15z-ef2000 | 2022-02-01 | Yes | Yes | – | Yes | Yes | Yes |  | Mute button LED does not light up. |  |
| Victus 16-d1xxx | 2022-05-24 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |  |
| Victus 16-s1xxx | 2022-11-08 | Yes | Yes | Yes | Yes | Yes | Yes | Fan and backlight control with [kernel module](https://github.com/Vilez0/hp-wmi-fan-and-backlight-control) |  |  |
| Laptop 17-cn1035cl | 2022-10-11 | Yes | Yes | – | Yes | Yes | Yes | Camera: Untested |  |  |
| Laptop 17-cr0778ng | 2024-02-17 | Yes | No | – | Yes | Yes | Untested | Camera: Untested | Sound might be fixed in kernel 6.8-rc4, but is untested. \*[\[1\]](https://lore.kernel.org/lkml/87zfwpmzdb.wl-tiwai@suse.de/) Webcam privacy shutter works. Mute Button for sound works, but does not light up. Mute Button for microphone does not work at all. |  |
| Dev One | 2022-06-02 | Yes | Yes | – | Yes | Yes | Yes |  | install [hp-vendor-dkms-git](https://aur.archlinux.org/packages/hp-vendor-dkms-git/) (AUR) for fan speed and battery stats |  |
| X2 210 G2 | 2024-02-27 | Yes | Yes\* | – | Yes | Yes | Partial: machine suspends, but randomly(?) wakes up again | Partial: Touchscreen/tablet mode works, front camera works, rear camera does not work | \*Sound needs `snd_soc_sst_bytcr_rt5640.quirk=0x403420` for headphone detection to work. Mute button LED does not light up.<br>With newer kernels (6.2.?), there seem to be CPU lock-ups if the atomisp-firmware is not installed. Installing `shisp_2401a0_v21.bin` from [intel-aero's repository](https://github.com/intel-aero/meta-intel-aero-base/tree/master/recipes-kernel/linux/linux-yocto) seems to solve this. |  |
| Victus 15-ec2008ax | 2022-12-08 | Yes | Yes | Untested | Yes\* | Yes | Hibernation: Untested |  | \*Wi-Fi toggles on lid open |  |
| Pro x360 435 G9 Convertible 6F259EA | 2023-07-08 | Yes | Yes | – | Yes | Yes | Untested | No\*:<br>Tablet Mode Detection/Automatic On Screen Keyboard Automatic Screen Rotation Microphone Mute Button and LED Volume Mute Button LED | \*tested with Gnome shell version 44.1 |  |
| 15-ba008ca | 2024-06-20 | Yes | Yes | Untested | Yes | Untested | Untested |  |  |  |
| Dragonfly 13.5 inch G4 | 2025-08-16 | Yes | Yes\* | – | Yes | Yes | Yes | Untested: NFC | \*CS35L41 amplifier needs [kernel driver patch](https://lore.kernel.org/linux-sound/20241122044435.28061-1-me@nicho1as.wang/T/#u) available as [snd-hda-scodec-cs35l41-sandwalker-dkms-git](https://aur.archlinux.org/packages/snd-hda-scodec-cs35l41-sandwalker-dkms-git/) (AUR);<br>MIPI camera does not have `/dev/video*` V4L2 interface like UVC webcams. |  |
| OmniBook Ultra Flip 14-fh000 | 2025-04-02 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Untested | Yes | Yes | Yes | Untested: fingerprint reader, tablet mode detection | Needs Linux >= 6.13.<br>\* Speaker/headphones switch issue tracked [here](https://github.com/thesofproject/linux/issues/5370). |  |
| [Laptop 15s-eq1009no](../HP_Laptop_15s-eq1009no.md) | 2025-07-20 | Yes | Yes | – | Yes | Untested | Untested |  |  |  |
| HP Notebook 17-ca1600ng | 2026-09-26 | Yes | Yes | Yes | Yes | Yes | No |  | No powersave/performance settings |  |
| [OmniBook 7 AI 14-fr0220nw](../HP_OmniBook_7_AI_14-fr0220nw.md) | 2026-02-07 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes |  |  |  |
| Notebook 247 G8 \[AMD Ryzen 5 3500U\] | 2026-02-09 | Yes | Yes | Untested | Yes | Yes | Yes |  |  |  |
| OmniBook X Flip 14-fm0xxx | 2026-09-24 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes | Screen rotation: requires OEM firmware\* | \* Screen rotation/tablet mode requires extracting `ishS_SI_5.8.0.7718.bin` from Windows DriverStore and placing it in `/usr/lib/firmware/intel/ish/ish_lnlm_12128606.bin`.<br>\* Speaker/headphone switching issue tracked [here](https://github.com/thesofproject/linux/issues/5370). |  |

### Pavilion

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Pavilion DV2172EA | 2007-07-12 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Pavilion DM1-1150SL | 2010-02-19 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Pavilion dv5055ea | 2010-03-11 | Yes | Yes | Yes | Yes | – | Untested |  | DVD and Multimedia button not working |
| Pavilion dv6605ed | 2008-03-31 | Yes | Yes | Yes | Yes | Untested | Partial: No hibernation. | Remote: DVD, Quickplay, and Windows MCE buttons do not work |  |
| Pavilion dv6018 | 2008-01-26 | Yes | Yes | Yes | Yes | – | Hibernation: Untested |  | Use `Option "XkbModel" "hpzt11xx"` in [Xorg](../Xorg.md) configuration for sensors and remote |
| Pavilion dv9530em | 2009-06-12 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Pavilion TX1220US (GA647UA) | 2008-06-24 | Yes | Yes | Yes | Yes | Untested | Untested | Touch screen: (appears to work; have not calibrated)<br>Remote: not working<br>Hot keys: not tested | Hot keys and touch screen reportedly works on other distributions. |
| Pavilion dv6-2115sa | 2010-11-06 | Yes | Yes\* | Untested | Yes | Untested | Partial: No sleep. | Remote: Some buttons do not work | \*To prevent output to both headphones and speakers simultaneously, set the [module parameters](../Kernel_module.md#setting-module-options) `snd-hda-intel model=hp-dv5` |
| Pavilion g4 | 2014-10-24 | Yes | Yes | Yes | Bad performance | No | Yes |  |  |
| Pavilion Ultrabook 15-b030st | 2015-06-06 | Yes | Yes | Untested | Yes | No | Untested |  |  |
| Pavilion g6-1d85nr | 2026-03-18 | Yes | Yes | Yes | Yes | – | Yes |  |  |
| Pavilion g6-2379sr | 2016-09-04 | Yes | Yes | Yes | Bad performance | No | Partial: No hibernation. |  | Big problems with Wi-Fi card RT3290. Best choice is to use LAN Internet, or change Wi-Fi card.<br>Poor sound quality. |
| Pavilion 15-cw0xxx | 2020-01-09 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested |  | [Install](../Help/Reading.md#installation-of-packages) [amd-ucode](https://archlinux.org/packages/?name=amd-ucode) or CPU speed is capped to 2 GHz |
| Pavilion 15-ab214nt | 2019-08-30 | Yes | Yes | Yes | Yes | Yes | Yes |  | Hang on boot or shutdown without [kernel parameter](../Kernel_parameters.md) `pci=nomsi` |
| Pavilion 15-au624tx | 2020-04-24 | Yes | Yes\* | Yes | Yes | Yes | Hibernation: Untested |  | \*Mute LED requires configuration |
| [Pavilion 15-cx0xxx](../HP_Pavilion_15-cx0xxx.md) | 2022-03-19 | Yes | Yes\* | Yes | Yes | Yes | Yes | Hot keys: Partial | \*Mute LED requires configuration |
| Pavilion 14-ce0xxx | 2019-08-28 | Yes | Yes | Yes | Yes | Untested | Yes | Webcam: Untested | Wi-Fi needs out of tree driver from GitHub. |
| [Pavilion 13-a252ur](../HP_Pavilion_13-a252ur.md) | 2020-06-16 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Pavilion 15-cs3019nf | 2021-03-14 | Yes | Yes | Yes | Yes | Yes | Yes |  | Ethernet card not supported by ipxe |
| Pavilion Gaming 17-cd1013na | 2021-11-25 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested | Hotkeys: brightness, airplane mode, pause media NOT working (help does not seem to do anything). SD Card Reader: NOT working ("Unassigned class" in *lspci*). HDMI: Makes the desktop extremely laggy unless duplicating the laptop screen. Keyboard backlight: Sometimes disables the next boot (maybe not a Linux issue), keypresses activate the backlight but not mouse movement. PC speaker: working (use kernel parameter `acpi_osi=Linux`). | Fans cannot be controlled (NVIDIA GPU can reach up to 90°C). Upower takes up to a minute to realize the charger has been dis/connected. |
| Pavilion Gaming 15-ec1086nw | 2021-08-27 | HDMI: Untested | Yes | Yes | Yes | Untested | Untested |  | Fans can not be software controlled, UEFI does **not** support [Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) |
| Pavilion Aero 13-be0214nw | 2021-09-17 | Yes | Yes | – | Yes | Yes | Yes\* | No: Fingerprint scanner | \*Suspend has issues on kernel 5.14 without `iommu=soft` kernel parameter (screen does not light up after waking up and system seems to be unresponsive)<br>Fingerprint scanner (`04f3:0c00`) is not supported by libfprint<br>Mute light on `F5` does not work |
| Pavilion X2 10 | 2022-03-20 | Yes | Yes | – | Yes | Yes | Yes | Partial:Camera does not work | Mute button LED does not light up.<br>With newer kernels (6.2.?), there seems to be an increased likelihood for CPU lock-ups. Using [linux-lts](https://archlinux.org/packages/?name=linux-lts) works. |
| Pavilion 15-eh2085cl | 2022-06-09 | Yes | Yes | Yes | No\* | Yes | Untested |  | \*[rtw8852be](https://github.com/lwfinger/rtw8852be) is broken. Changes to [Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) setting must be saved with `F10`, not "Save and exit" in the GUI. |
| Pavilion x360 Convertible 14-dy1xxx | 2022-12-30 | Yes | Yes | – | Yes | Yes | Yes\* | No: Fingerprint Scanner | \*Has intermittent issues with the lid wake sensor |
| Pavilion x360 Convertible 14-dw1xxx | 2025-02-25 | Yes | Yes\* | – | Yes | Yes | Yes | No: Fingerprint Scanner, Mute Button LED | \*Sound driver does not appear when running `cat /proc/asound/cards` in terminal after installing Arch. You will have to plug in a sound device first, second unplug said device and restart. You should have sound. |
| Pavilion Aero 13-be2775ng | 2024-08-03 | Yes | Yes | – | Yes | Yes | Yes | No: Fingerprint scanner |  |
| Pavilion Plus 14 (AMD) 14-ey0XXX | 2025-08-16 | Yes | Yes | – | Yes | Yes | 9 hours of battery life | – | Keyboard backlight only via hardware buttons |
| Pavilion 15-cs1506sa | 2025-11-30 | Yes | Yes | Untested | Yes | Yes | Untested | No: Mute Button LED | – |
| Pavilion 15-cw1063wm | 2026-05-24 | Yes | Yes | Yes | Yes | Yes | Untested | Unable to control fan speed in Linux, but fans do spin up automatically based on load | See [#Omen 15 ax210TX](HP.md#omen-15-ax210tx) to enable the mute LED |

### ProBook

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ProBook 440 G1 | 2025-06-26 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ProBook 440 G4](../HP_ProBook_440_G4.md) | 2017-06-04 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ProBook 445 G7 | 2020-08-13 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader: Partial | Fingerprint reader support varies with the manufacturer.<br>e.g. Some variants of the Synaptics FS7604 do not work [due to missing drivers](https://linux-hardware.org/?probe=6507b9ca49). |
| [ProBook 450 G7](../HP_ProBook_450_G7.md) | 2021-12-09 | Yes | Yes\* | Yes | Yes | Yes | Yes |  | \*Microphone does not work |
| ProBook 450 G5 | 2019-05-26 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint scanner: works with [libfprint-vfs_proprietary-git](https://aur.archlinux.org/packages/libfprint-vfs_proprietary-git/) (AUR) and [fprintd-vfs_proprietary](https://aur.archlinux.org/packages/fprintd-vfs_proprietary/) (AUR), see [Fprint](../Fprint.md) |  |
| ProBook 450 G6 | 2019-03-30 | NVIDIA: Untested | Yes | Yes | Yes | Yes | Hibernation: Untested | Webcam, Card reader, Fingerprint scanner: Untested | `Fn` button light stuck on. `Fn+F11` (Wi-Fi) cannot be set (the other "special" buttons are fine). Touchpad may lag after hibernation. |
| ProBook 440 G6 | 2019-11-12 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested | No: Brightness controls and mute/unmute mic.<br>Fingerprint scanner. | Touchpad does not work after suspend: [reload i2c_hid kernel module to fix](https://superuser.com/questions/1446247/lazy-touchpad-on-ubuntu-after-suspend-synps-2-synaptics-touchpad-disappears-f/1449190) |
| ProBook 440 G8 | 2024-06-16 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested |  |  |
| ProBook 430 G6 | 2019-11-18 | Yes | Yes | Yes | Yes | Yes | Yes | Brightness control works after bios update (2019.11) with kernel 5.3.11<br>Fingerprint scanner: Untested | Touchpad does not work after suspend: [reload i2c_hid kernel module to fix](https://superuser.com/questions/1446247/lazy-touchpad-on-ubuntu-after-suspend-synps-2-synaptics-touchpad-disappears-f/1449190)<br>Same workaround needed for Ethernet in a bridge |
| [ProBook x360 435 G7](../HP_ProBook_x360_435_G7.md) | 2026-10-16 | Yes | Yes | – | Yes | Yes | Partial: S3 only, wake-ups at low battery\* | Fingerprint scanner may need manual setup\* | \*See dedicated page |
| ProBook 640 G8 | 2026-04-05 | Yes | Yes | Yes | Yes | Yes | Yes | Yes |  |

### Spectre

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [Spectre x360 (2020)](../HP_Spectre_x360_(2020).md) | 2022-02-26 | Yes | Yes\* | – | Yes | Yes | Untested | Experimental: Fingerprint scanner | \*See dedicated page. |
| [Spectre x360 13-ap0xxxx](../HP_Spectre_x360_13-ap0xxxx.md) | 2020-09-07 | Yes | Yes\* | – | Yes | Yes | Hibernation: Untested | No: Fingerprint scanner | \*See dedicated page. |
| Spectre x360 15-bl1XX | 2021-03-25 | Yes | Yes | – | Yes | Yes | Untested |  |  |

### ZBook

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [ZBook 14u G6](../HP_ZBook_14u_G6.md) | 2021-06-03 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ZBook 14u G9 | 2023-12-20 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Untested |  |  |
| ZBook Firefly 14 G10 A | 2024-06-14 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| ZBook Firefly 15 G7 | 2024-08-31 | Yes | Yes | – | Yes | Yes | Yes | Smart card reader: Untested |  |
| ZBook Power 16 G11 | 2025-03-18 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes\* | Yes\*\* | \* [power-profiles-daemon](https://archlinux.org/packages/?name=power-profiles-daemon) required<br>\*\* [fprintd](../Fprint.md) and [libfprint](https://archlinux.org/packages/?name=libfprint) required |

## Troubleshooting

### UEFI boot loader not found

> **Note:** Make sure you have the latest HP [UEFI](../Unified_Extensible_Firmware_Interface.md) firmware installed.

Even if [UEFI](../Unified_Extensible_Firmware_Interface.md), [Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) and (e.g.) [GRUB](../GRUB.md) are correctly configured and with the correct UEFI NVRAM variables set, the system may not boot from the HDD/SSD. The problem is that HP hard coded the paths for the OS boot manager in their UEFI boot manager to `\EFI\Microsoft\Boot\bootmgfw.efi` to boot Microsoft Windows, regardless of how the UEFI NVRAM variables are changed. There are two workarounds:

#### Using the "Customized Boot" path option (recommended, may not be available for all models)

The latest HP firmware allows defining a “Customized Boot” path in the UEFI pre-boot graphical environment. Select the “Customized Boot” option in the UEFI pre-boot graphical environment under “Boot Options” and set the path to your OS boot loader on the ESP (see [EFI system partition](../EFI_system_partition.md)), e.g.:

`\EFI\grub\grubx64.efi`

Always verify the correct path to the .efi file. Also, adjust the device boot order (also in the UEFI pre-boot graphical environment) to boot this entry first.

#### Change the OS boot loader path to match the hard coded path

> **This article or section is being considered for removal.** **Reason:** Duplicates [Unified Extensible Firmware Interface#UEFI boot loader does not show up in firmware menu](../Unified_Extensible_Firmware_Interface.md#uefi-boot-loader-does-not-show-up-in-firmware-menu). (Discuss in [Talk:Laptop/HP](https://wiki.archlinux.org/title/Talk:Laptop/HP))

> **Warning:**
> - This method is not recommended, as it will create conflicts in a dual boot setup with Microsoft Windows. Also, everytime you install GRUB, you have to remember to copy it to the hard coded path.
> - If you are trying to boot on a the mSATA port (m.2 SSD), this is the only working method.

Change the UEFI application path of the OS boot loader to that hard coded path. On your [EFI system partition](../EFI_system_partition.md); e.g. with `esp` being the [EFI system partition](../EFI_system_partition.md) mountpoint:

```
# mkdir -p esp/EFI/Microsoft/Boot
# cp esp/EFI/grub/grubx64.efi esp/EFI/Microsoft/Boot/bootmgfw.efi
```

or

```
# mkdir -p esp/EFI/BOOT
# cp esp/EFI/grub/grubx64.efi esp/EFI/BOOT/BOOTx64.EFI
```

### Fan noise

Since Linux 4.1x, laptop's fan may not spin down to a lower rev step (and noise) effectively appearing stuck at higher spinning speed with no apparent temperature reason. Possible workarounds are loading a 3D application, a quick suspend to ram or power off for more than 10 minutes. If those tricks do not work, the max CPU frequency can be set to a lower one. See [CPU frequency scaling#Setting maximum and minimum frequencies](../CPU_frequency_scaling.md#setting-maximum-and-minimum-frequencies). Related: [\[2\]](https://bbs.archlinux.org/viewtopic.php?id=192255) [\[3\]](https://bugzilla.kernel.org/show_bug.cgi?id=153281)

### Compaq 8510w

Follow the steps outlined in [Suspend and hibernate#Hibernation](../Power_management/Suspend_and_hibernate.md#hibernation). The suspend to disk process works correctly, but the laptop does not power itself off. To fix this, create the following file:

`/etc/systemd/system/sleep.conf`
```
[Sleep]
HibernateMode=shutdown
```

This file tells [systemd](../Systemd.md) to write `shutdown` instead of `platform` to `/sys/power/disk` before writing `disk` to `/sys/power/state`.

### Pavilion au624tx

For making the mute LED work, append `model=alc295-hp-x360` to `snd-hda-intel`'s [kernel module parameters](../Kernel_module.md#setting-module-options).

### Omen 15 ax210TX

For making the mute LED work, append `model=hp-mute-led-mic3` to `snd-hda-intel`'s [kernel module parameters](../Kernel_module.md#setting-module-options).

### ProBook x360 440 G1

For making the mute LED work, append `model=hp-dock` to `snd-hda-intel`'s [kernel module parameters](../Kernel_module.md#setting-module-options).

### EliteBook U82 family (835 G9/845 G9/865 G9/845 G10)

#### Flickering or constant solid white screen

Upgrade to kernel >= 6.2.7 and add the following to your kernel boot parameters:

```
amdgpu.sg_display=0
```

Check it the parameter was applied successfully with:

```
$ cat /proc/cmdline
```

Driver issue tracker: [GitLab](https://gitlab.freedesktop.org/drm/amd/-/issues/2354#note_1829617)

#### CPU Freq locked at 400-500MHz after AC power unplugged

For EliteBook 845 G10 with AMD Ryzen 7 PRO 7840HS, the CPU frequency may be locked at 400-544MHz when switched to battery, a workaround is to blacklist the \`amd_pmf\` module.

`/etc/modprobe.d/cpufreq.conf`
```
blacklist amd-pmf
```

Driver issue tracker: [Bugzilla](https://bugzilla.kernel.org/show_bug.cgi?id=217571)

### Hardware buttons for volume do not work

If the hardware buttons for volume don't work, add `enable_5_button_array=1` to `intel_hid`'s [kernel module parameters](../Kernel_module.md#setting-module-options).

### Power issues on board 8E35

Board `8E35` (see `/sys/class/dmi/id/board_name`) is found in HP OMEN 16-ap0xxx models with an AMD Ryzen 9 8940HX and an NVIDIA RTX 5060 or 5070. Laptops with this board do not fully power off after shutting down from Linux: the firmware's `_PTS` method does not power off the [NVIDIA](../NVIDIA.md) GPU, so at least the GPU stays powered and the laptop keeps drawing about 15–20 W [\[4\]](https://forums.developer.nvidia.com/t/hp-omen-16-rtx-5060-battery-drains-after-shutdown-on-linux-gps-acpi-dsm-bug/364074), both on battery and when plugged in. This can heat the laptop to over 85 °C. As of BIOS F.13, the issue is not fixed.

Workarounds:

- After shutting down, hold the power button for 5 seconds to force a hardware power-off.
- On [dual boot systems](../Dual_boot_with_Windows.md), shut down from Windows instead.
- [Override the DSDT](../DSDT.md) so that `_PTS` sets `\_SB.PCI0.GPP0.PEGP.OMPR` to `3` and calls `\_SB.PCI0.GPP0.PEGP._PS3` when `Arg0 == 5`, as done by [omen-acpi](https://github.com/paolo-de-marinis/omen-acpi). This requires the NVIDIA driver to be loaded and kernel lockdown to be disabled, and has to be recreated after BIOS updates.
