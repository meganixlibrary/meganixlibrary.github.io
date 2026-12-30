---
title: "uim"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Uim"
license: "GFDL-1.3-or-later"
aliases: ["UIM"]
categories: ["Input methods"]
revision: 791451
updated: "2023-10-29"
---

# uim

> **This article or section needs expansion.** **Reason:** Move language-independent parts of [Input Japanese using uim](Input_Japanese_using_uim.md) here. (Discuss in [Talk:Uim](https://wiki.archlinux.org/title/Talk:Uim))

[uim](https://github.com/uim/uim/wiki/WhatsUim) (universal input method) is a multilingual [input method](Input_method.md) framework.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [uim](https://aur.archlinux.org/packages/uim/) (AUR) package.

## Usage

Add the following to [xprofile](Xprofile.md) or [xinitrc](Xinit.md#xinitrc):

```
export GTK_IM_MODULE=uim
export QT_IM_MODULE=uim
uim-xim &
export XMODIFIERS=@im=uim
```

*uim* provides several toolbars (`uim-toolbar-*`), if you want to autostart one you can also do it here.

## Configuration

*uim* provides several GUI preference editors (`uim-pref-*`).

Choose your preferred input method as *Default input method*.

> **The factual accuracy of this article or section is disputed.** **Reason:** Running `uim-xim` does not seem to apply settings, restarting applications however seems to do the trick. (Discuss in [Talk:Uim](https://wiki.archlinux.org/title/Talk:Uim))

You can run `uim-xim` or restart [X](Xorg.md) to test your settings.

## See also

- [GitHub wiki introduction](https://github.com/uim/uim/wiki/What%27s-uim%3F)
- [Wikibook introduction](https://en.wikibooks.org/wiki/Uim/Introduction)
- [Wikipedia:uim](https://en.wikipedia.org/wiki/uim)
