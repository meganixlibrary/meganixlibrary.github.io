---
title: "Lenovo ThinkPad P16s (AMD) Gen 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_P16s_(AMD)_Gen_2"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 833601
updated: "2025-05-10"
---

# Lenovo ThinkPad P16s (AMD) Gen 2

## S3 sleep not available

This laptop does not support S3 sleep, but only S2idle. For short suspend phases, this is probably fine. For prolonged suspension, you might want to consider hibernating instead.

## Accessibility in firmware setup

High contrast black on white with large type. Unfortunately the selected menu item is indicated with faint dotted lines, which would make it hard to read for those with visual limitations. There is also no Setup UI option to make the graphical BIOS setup text-mode again, unlike previous models.

> **Note:** Blind users should request the help of a sighted person to change BIOS settings.

This device has no diagnostic LEDs but relies on audible beep codes.

## Unreliable mic mute LED

> **The factual accuracy of this article or section is disputed.** **Reason:** [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) and [alsa-firmware](https://archlinux.org/packages/?name=alsa-firmware) packages are for very different sound chips. I see no reason to install them both for the only sound card. I suspect that [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) is the only needed package, if it is not so—please, explain why. (Discuss in [Talk:Lenovo ThinkPad P16s (AMD) Gen 2](https://wiki.archlinux.org/title/Talk:Lenovo_ThinkPad_P16s_%28AMD%29_Gen_2))

The mic mute LED on key `F4` likes to be permanently on. Installing [alsa-firmware](https://archlinux.org/packages/?name=alsa-firmware) and [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) resolves this. Still, check the actual mic setting before saying something embarrassing into a voice chat.

## Hang on resume

While fixed in firmware for the T14s models, the P16s (and P16v) still needs a workaround for an issue with the `ath11k_pci` module that occurs when resuming from either suspend or hibernation. Unloading the module prior to suspend/hibernate and loading it again on resume resolves the issue. You should also restart your network manager to avoid issues after resuming.

Put this executable script at the path `/usr/lib/systemd/system-sleep/ath11k_pci`, and adjust if you use a different network manager than [systemd-networkd](Systemd-networkd.md) or [NetworkManager](NetworkManager.md):

```
#!/bin/sh

start_nm() {
	systemctl is-enabled NetworkManager.service && systemctl start NetworkManager.service
}

start_systemd_networkd() {
	systemctl is-enabled systemd-networkd.socket && systemctl start systemd-networkd.socket
	systemctl is-enabled systemd-networkd.service && systemctl start systemd-networkd.service
}

case $1 in
	pre) /usr/bin/systemctl stop NetworkManager.service systemd-networkd.service systemd-networkd.socket; /usr/bin/modprobe -r ath11k_pci ;;
	post) start_nm; start_systemd_networkd; /usr/bin/modprobe ath11k_pci || exit 0 ;;
esac
```
