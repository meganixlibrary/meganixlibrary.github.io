---
title: "Lenovo ThinkBook 13s-IML"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkBook_13s-IML"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 884340
updated: "2026-09-04"
---

# Lenovo ThinkBook 13s-IML

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU | `8086:9b41` | Yes |
| Webcam | `04f2:b61e` | Yes |
| Wi-Fi | `8086:02f0` | Yes |
| Bluetooth | `8087:0aaa` | Yes |
| Fingerprint reader | `04f3:0c02` | No |
| [Audio](Lenovo_ThinkBook_13s-IML.md#microphone) | `8086:02c8` | Yes |

The **Lenovo ThinkBook 13s-IML** (model 20RR) is a 13.3" ultrabook with a Comet Lake-U processor (e.g. Intel Core i5-10210U), Intel UHD Graphics, and an Intel 400 Series Chipset Family platform (CNVi Wi-Fi/Bluetooth, SOF-based audio).

## Firmware

[fwupd](Fwupd.md) supports this device: the system firmware (UEFI, LENOVO 20RR) is updatable via capsule-on-disk (UEFI ESRT), as reported by `fwupdmgr get-devices`.

## Microphone

The internal digital microphone (DMIC) is detected by the SOF driver but produces no audio signal in any application, even though ALSA/PipeWire report it as unmuted with normal gain. This is caused by the DMIC being wired to the second PDM bus (PDM1) while the default `sof-hda-generic-2ch.tplg` topology assumes PDM0. The same root cause is tracked upstream for related Comet Lake-U Lenovo/HP models as [thesofproject/linux#2460](https://github.com/thesofproject/linux/issues/2460) (label `DMIC-PDM1`).

Confirm the diagnosis:

```
# journalctl -k -b --grep="loading topology"
```

If this reports `sof-hda-generic-2ch.tplg` (not `-pdm1`), force the alternate topology already shipped in [sof-firmware](https://archlinux.org/packages/?name=sof-firmware):

`/etc/modprobe.d/sof-mic-fix.conf`
```
options snd_sof tplg_filename=sof-hda-generic-2ch-pdm1.tplg
```

A reboot is required for the new topology to load. Afterwards the [journal](Systemd/Journal.md) should report loading `sof-hda-generic-2ch-pdm1.tplg`, and the microphone works normally.

## See also

- [thesofproject/linux#2460 — DMIC-PDM1 tracking issue](https://github.com/thesofproject/linux/issues/2460)
- [Linux Hardware Database — ThinkBook 13s-IML reports](https://linux-hardware.org/?probe=search&search=ThinkBook+13s-IML)
