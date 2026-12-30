---
title: "ASUS ROG STRIX G732LXS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_ROG_STRIX_G732LXS"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 875546
updated: "2026-05-17"
---

# ASUS ROG STRIX G732LXS

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (NVIDIA) |  | Yes |
| Wireless |  | Yes |
| Ethernet |  | Yes |
| [Audio](ASUS_ROG_STRIX_G732LXS.md#audio) |  | Yes |
| Touchpad |  | Yes |
| Bluetooth |  | Yes |

## Audio

### Speakers not working/quiet

You need to create:

`/etc/modprobe.d/alsa-base.conf`
```
snd_hda_intel: model=1043:1982,1043:1982
```

You can check

```
alsa-info.sh --no-upload
```

to see which card is normally added to PCH and which to NVidia. You can see it after the *Soundcards recognised by ALSA* section Both are using snd_hda_nvidia and you normally can only apply the model to that and you want to apply to PCH. So if that comes after Nvidia you can only use

```
snd_hda_intel: model=,1043:1982
```

And you are good to go. Or

```
snd_hda_intel: model=1043:1982
```

if PCH is the first one.

## Video

Works with envycontrol or optimus it seems to have better performance with only using NVIDIA and not hybrid.

Using supergfxctl and an external monitor created a very laggy experience when the laptop screen was turned off. Also for some reason optimus does not always start with the latest kernel. At this point I would suggest using envycontrol if you would like to use nvidia only.

See <https://asus-linux.org/>
