---
title: "ASUS Zenbook UM3402YA"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_Zenbook_UM3402YA"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 884212
updated: "2026-09-02"
---

# ASUS Zenbook UM3402YA

## Audio

On kernels 6.8+ where audio works at boot, one speaker (typically the right channel) may go silent after suspend/resume. The CS35L41 amplifier firmware fails to reinitialize due to missing ACPI GPIO reset pin, leaving the amp bound but without firmware (`FW EN: 0` in kernel log).

Symptoms:

- One speaker goes silent after suspend, the other works fine
- ALSA mixer shows balanced levels (issue is at kernel driver level)
- Reboot temporarily fixes it
- `journalctl -b -k | grep cs35l41` shows `Cannot Initialize Firmware. Error: -16` on the affected amp

> **Warning:** Do **not** attempt `modprobe -r` / `modprobe` while the issue is active — this kills **both** speakers and only a reboot recovers.

The workaround is to unload the CS35L41 modules **before** suspend (while the I2C bus is still clean) and reload them after resume. Create the following [system-sleep hook](Power_management.md):

`/usr/lib/systemd/system-sleep/cs35l41-fix.sh`
```
#!/bin/sh
case $1 in
  pre)
    modprobe -r snd_hda_scodec_cs35l41_i2c snd_hda_scodec_cs35l41_spi 2>/dev/null
    modprobe -r snd_hda_scodec_cs35l41 2>/dev/null
    ;;
  post)
    modprobe snd_hda_scodec_cs35l41_i2c 2>/dev/null
    ;;
esac
```

Make it [executable](Help/Reading.md#make-executable)

No PipeWire restart is needed — the CS35L41 modules have zero direct users even while audio is playing.

## Bluetooth

If you have kept Windows in dual-boot and cannot get Bluetooth working: power-off your laptop, then hold power button for 60 seconds. That will reset UEFI settings, so disable Secure Boot again if needed. After that Bluetooth will be detected and work properly.

## Fingerprint

See [fprint](Fprint.md), in particular [fprint#Enrolling works but verifying does not](Fprint.md#enrolling-works-but-verifying-does-not) for tips on how to use the sensor.

> **Note:**
> - You should move same finger several times through power button with speed of 1-2 seconds instead of holding or tapping on button.
> - Tip (of the finger): If you still have problems with recognition, then try using your pinky finger. It will go from "almost never working" to "almost always working". The core of the problem is the sensor being too small for fprint, so the solution is making the recognizable finger smaller.

## Fan control

See [ASUS Zenbook UM3402YAR#Fan control](ASUS_Zenbook_UM3402YAR.md#fan-control).

## See also

- [Laptop](Laptop.md)
- [Laptop/ASUS](Laptop/ASUS.md)
