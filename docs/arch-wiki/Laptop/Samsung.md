---
title: "Laptop/Samsung"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Samsung"
license: "GFDL-1.3-or-later"
categories: ["Samsung"]
revision: 883945
updated: "2026-08-27"
---

# Laptop/Samsung

[Acer](Acer.md) – [Apple](Apple.md) – [ASUS](ASUS.md) – [Dell](Dell.md) – [Framework](Framework.md) – [HP](HP.md) – [IBM/Lenovo](Lenovo.md) – [MSI](MSI.md) – Samsung – [Sony](Sony.md) – [Toshiba](Toshiba.md) – [Other](Other.md)

> **This article or section needs expansion.** **Reason:** Merge some of the shorter pages from [Category:Samsung](../Category/Samsung.md) (Discuss in [Talk:Laptop/Samsung](https://wiki.archlinux.org/title/Talk:Laptop/Samsung))

## Model list

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| R65-Pro T5500 Boteez | 2008-06-24 | Yes | Yes | Yes | Yes | – | Untested |  |  |
| Q45 T5750 | 2009-09-24 | Yes | Yes | Yes | Yes | – | Yes |  |  |
| NC110 | 2011-08-19 | Yes | Yes | Yes | Yes | Untested | Hibernation: Untested |  |  |
| QX411 W02UB | 2011-08-19 | Yes | Yes | Yes | Yes | – | Yes |  |  |
| NP730U3E (Series 7 Ultra) | 2013-06-01 | External display: Untested | Yes | Yes | Yes | Untested | Hibernation: Untested | Cannot wake up on lid open | Fn keys: only brightness and sound work out-of-the-box. |
| NC20 | 2013-06-30 | Yes | Yes | Yes | Yes | Yes | Untested | Camera:Untested | Fix screen flickering with `modprobe.blacklist=viafb` |
| NP535U3C (Series 5) | 2016-03-01 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested | Card reader: Untested |  |
| Notebook 7 Spin NP740U3L-L02US | 2016-07-01 | Yes | Yes | – | Yes | Untested | Untested | Need to work on touchpad sensitivity<br>Dual booting required shutting off [Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) |  |
| ATIV Smart PC Pro XE700T1C | 2021-05-09 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| Galaxy Book Pro 360 | 2021-12-15 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Keyboard backlight: No<br>Fingerprint reader: No<br>Battery protection cannot be adjusted. | Touch does not work in rEFInd (absolute pointer protocol not implemented correctly). |
| Galaxy Book Flex2 5G | 2022-04-02 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Fingerprint reader: No<br>Battery protection cannot be adjusted. | \*Internal speakers will not turn on |
| Galaxy Book2 Pro (NP930XED-KB2US) | 2022-06-27 | Yes | Partial \* | – | Yes | Yes | Yes | Control OLED backlight with [icc-brightness-gnome-git](https://aur.archlinux.org/packages/icc-brightness-gnome-git/) (AUR)<br>Fingerprint reader: Untested | \*only headphone and bluetooth output work, speaker does not (linux 5.17) |
| Galaxy Book2 360 (NP730QED-KF2BR or NP950QED-KB1US) | 2022-04-01 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Use `i915.enable_ dpcd_backlight=3` [kernel parameter](../Kernel_parameters.md) to enable [backlight](../Backlight.md#unable-to-control-edp-panel-brightness-intel-i915-only) control.[\[1\]](https://gitlab.freedesktop.org/drm/intel/-/issues/6466#note_1479749)<br>Fingerprint reader: does not work. Keyboard backlight control: does not work. | To turn on laptop speakers, execute shell script[\[2\]](https://pastebin.com/45ksYAXX)[\[3\]](https://github.com/thesofproject/linux/issues/4055) and startup from systemd[\[4\]](https://pastebin.com/1qjTF1UZ). |
| Galaxy Book2 (NP550XED-KF2BR or NP550XED-KF3BR) | 2023-12-01 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | [Yes\*](../CPU_frequency_scaling.md#power-profiles-daemon) | Fn keys for brightness, audio, display settings, and turning off touchpad and screen work.<br>CPU Frequency Scaling works graphically on GNOME, but the FN+F11 key doesn't change it as it does on the native Windows 11.<br>Other fn keys do not seem to do anything, but might be configuration issue on my desktop environment.<br>Some troubles when dual booting because of a firmware bug on NVRAM on manual installation with GRUB, but [Archinstall](https://wiki.archlinux.org/title/Archinstall) seems to work it around. |  |
| Galaxy Book2 Pro 360 (NP930QED-KC1US) | 2026-01-26 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Keyboard backlight<br>Fingerprint reader |  |
| Galaxy Book3 (NP750XFG-KB1AR) | 2026-02-12 | Yes | Yes | – | Yes | Yes | Yes |  | Hibernation and `s2idle` work. `ACPI` warnings are shown when booting. |
| Galaxy Book3 360 | 2024-02-09 | Yes | Yes | – | Yes | Yes | Yes | Keyboard backlight<br>Fingerprint reader | SD card reader needs<br>`/etc/modules-load.d/ohci_hcd.conf`<br>```<br>ohci_hcd<br>``` |
| Galaxy Book4 | 2024-02-26 | Yes | Yes | Yes | Yes | Yes | Untested | Untested:<br>Keyboard backlight<br>Fingerprint reader<br>SD card reader | Adding `acpi_osi=! acpi_osi="Windows 2022"` to the [boot loader](../Arch_boot_process.md#boot-loader) config solves charging [\[5\]](https://bbs.archlinux.org/viewtopic.php?pid=2183365#p2183365). |
| Galaxy Book4 Ultra | 2024-05-13 | Yes | Partial \* | – | Yes | Yes | Untested | Keyboard backlight<br>Fingerprint reader<br>Camera | SD card reader untested \*Internal speakers will not turn on |
| Galaxy Book Flex (NP950QCG) | 2024-11-04 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Fingerprint reader | Only Fn keys for display brightness and sound work. |
| Galaxy Book4 Pro 360 | 2025-02-09 | Yes | Partial \* | – | Yes | Yes | Untested | Untested:<br>Fingerprint reader | \*Internal speakers will not turn on |
| Galaxy Book5 Pro | 2025-05-13 | Yes | Partial \* | – | Yes | Yes | Untested | Fingerprint reader<br>Keyboard backlight<br>Camera | \*Internal speakers will not turn on |
| Galaxy Book5 Pro 360 | 2026-03-31 | Yes | Partial \* | – | Yes | Yes | Untested | Untested:<br>SD Card<br>Fingerprint reader | \*Internal speakers, microphone and camera work using [samsung-galaxy-book-linux-fixes](https://github.com/Andycodeman/samsung-galaxy-book-linux-fixes).<br>Keyboard backlight works using [samsung-galaxy-book5-linux-drivers](https://github.com/PsychoPunkSage/samsung-galaxy-book5-linux-drivers) (use DKMS for persistence across kernel updates). |
| Galaxy Book6 Pro | 2026-07-07 | Yes | Yes | – | Yes | Yes | Untested (related: [\[6\]](https://github.com/dszczyt/awesome-galaxy_book6)) | Not working:<br>Camera<br><br>Working:<br>Microphone<br><br>Untested:<br>Fingerprint reader |  |
| Galaxy Book6 Ultra | 2026-08-27 | Yes | Yes | – | Yes | Yes | Yes | Not working:<br>Camera<br>Fingerprint reader |  |
