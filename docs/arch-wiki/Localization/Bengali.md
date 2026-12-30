---
title: "Localization/Bengali"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Localization/Bengali"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 829136
updated: "2025-03-15"
---

# Localization/Bengali

**Related articles**

- [Internationalization](../Localization.md)

This article describes how to set up a [Wikipedia:Bengali](https://en.wikipedia.org/wiki/Bengali) language environment. It does not cover setting up Bengali/Bangla input on the console.

## Fonts

- [ttf-freebanglafont](https://aur.archlinux.org/packages/ttf-freebanglafont/) (AUR) - Font for Bangla
- [Avro Unicode Fonts](https://www.omicronlab.com/bangla-fonts.html) & [Lipighor free fonts](https://lipighor.com/) - Install following [Fonts#Manual installation](../Fonts.md#manual-installation)

## Locale

Open `/etc/locale.gen` with your favorite text editor. And then uncomment `bn_BD.UTF-8 UTF-8` or `bn_IN.UTF-8 UTF-8`:

`/etc/locale.gen`
```
...
#bi_VU UTF-8
bn_BD UTF-8
#bn_IN UTF-8
...
```

and then run `locale-gen`. For more information please read this [article](../Locale.md)

## Input methods

There are multiple open source input method engines available:

- [Avro](https://linux.omicronlab.com/) supports phonetic input for Bangla in [IBus](../IBus.md) via [ibus-avro-git](https://aur.archlinux.org/packages/ibus-avro-git/) (AUR).
- [OpenBangla Keyboard](https://openbangla.github.io/) supports Bangla phonetic (Avro phonetic), Probhat, Munir Optima layout for Bangla in [IBus](../IBus.md) via [openbangla-keyboard](https://aur.archlinux.org/packages/openbangla-keyboard/) (AUR).
- [ibus-m17n](https://aur.archlinux.org/packages/ibus-m17n/) (AUR) provider for Unijoy, Inscript, Probhat, Disha and ITRANS

See [IBus](../IBus.md) to set up the engines above.

> **Note:** You have to enable these input method engines from IBus.

See also [Input method](../Input_method.md) for a list of available input-method frameworks.

## Troubleshooting

### Broken fonts in Firefox

Some applications (like [Firefox](../Firefox.md)) and Desktop Environments will use `ttf-font` ([ttf-dejavu](https://archlinux.org/packages/?name=ttf-dejavu), [ttf-liberation](https://archlinux.org/packages/?name=ttf-liberation), [ttf-bitstream-vera](https://archlinux.org/packages/?name=ttf-bitstream-vera), [ttf-droid](https://archlinux.org/packages/?name=ttf-droid), [gnu-free-fonts](https://archlinux.org/packages/?name=gnu-free-fonts), [noto-fonts](https://archlinux.org/packages/?name=noto-fonts), [ttf-croscore](https://archlinux.org/packages/?name=ttf-croscore), [ttf-ibm-plex](https://archlinux.org/packages/?name=ttf-ibm-plex)) by default. The [gnu-free-fonts](https://archlinux.org/packages/?name=gnu-free-fonts) do not have full support for Bengali characters alignment. Consider using [noto-fonts](https://archlinux.org/packages/?name=noto-fonts) over [ttf-dejavu](https://archlinux.org/packages/?name=ttf-dejavu) or [gnu-free-fonts](https://archlinux.org/packages/?name=gnu-free-fonts) as a `ttf-font` source.

### No IBus Support in GNOME

The IBus preferences does not work with GNOME. Make sure to enable Avro/OpenBangla from `gnome-control-center`.

## See also

- [ibus-avro](https://linux.omicronlab.com/)
- [OpenBangla Keyboard](https://openbangla.github.io/)
