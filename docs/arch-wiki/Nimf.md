---
title: "Nimf"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Nimf"
license: "GFDL-1.3-or-later"
categories: ["Input methods"]
revision: 795720
updated: "2024-01-01"
---

# Nimf

**Related articles**

- [Internationalization](Localization.md)
- [IBus](IBus.md)
- [SCIM](Smart_Common_Input_Method.md)
- [UIM](Uim.md)
- [Fcitx](Fcitx.md)

[Nimf](https://github.com/hamonikr/nimf) is a multilingual [input method framework](https://en.wikipedia.org/wiki/Input_method) which inherits Dasom.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [nimf](https://aur.archlinux.org/packages/nimf/) (AUR) package.

### Input method engines

The following engines are bundled in [nimf](https://aur.archlinux.org/packages/nimf/) (AUR):

- **nimf-libhangul** — for typing Korean hangul, based on [libhangul](https://archlinux.org/packages/?name=libhangul)
- **nimf-anthy** — for typing Japanese, based on [anthy](https://archlinux.org/packages/?name=anthy)
- **nimf-chewing** — for typing Chinese using Zhuyin, based on [libchewing](https://archlinux.org/packages/?name=libchewing)
- **nimf-rime** — for typing Chinese, based on [librime](https://archlinux.org/packages/?name=librime)

### Initial setup

Add the following lines to your desktop start up script files to register the input method modules and support [XIM](https://en.wikipedia.org/wiki/XIM) programs.

- Use [.xprofile](Xprofile.md) if you are using a [graphical display manager](Display_manager.md#graphical) like GDM, LightDM or SDDM.
- Use [.xinitrc](Xinit.md#xinitrc) if you are using [startx(1)](https://man.archlinux.org/man/startx.1) or [SLiM](SLiM.md).

```
export GTK_IM_MODULE=nimf
export QT4_IM_MODULE="nimf"
export QT_IM_MODULE=nimf
export XMODIFIERS="@im=nimf"
nimf &
```

Re-login to make these environment changes effective.

If you are using [GNOME](GNOME.md), you may need to run the following commands to use [nimf(1)](https://nimf-i18n.gitlab.io/reference/nimf.html):

```
$ gsettings set org.gnome.settings-daemon.plugins.keyboard active false
$ gsettings set org.gnome.settings-daemon.plugins.xsettings overrides "{'Gtk/IMModule':<'nimf'>}"
```

> **The factual accuracy of this article or section is disputed.** **Reason:** The *nimf* 1:1.3.0-1 package does not appear to have the *nimf-daemon* or *nimf-indicator* executables (which were added to this page in [Diff/658514](https://wiki.archlinux.org/title/Special:Diff/658514)). The only executables it has are *nimf* and *nimf-settings*. Thus, it *seems* that `nimf-daemon` should be changed to `nimf` (based on [Diff/527324](https://wiki.archlinux.org/title/Special:Diff/527324)) and `nimf-indicator` to `nimf-settings --gapplication-service` (since "this option is used to trigger the nimf indicator" [\[1\]](https://nimf-i18n.gitlab.io/reference/nimf-settings.html#id-1.3.3.5)). Note that this is coming from the perspective of a non-user. (Discuss in [Talk:Nimf](https://wiki.archlinux.org/title/Talk:Nimf))

If the indicator does not display the current state, then run the instance explicitly:

```
$ nimf-daemon
$ nimf-indicator
```

## Editing Settings

Use [nimf-settings(1)](https://nimf-i18n.gitlab.io/reference/nimf-settings.html) to edit *nimf* settings. You can launch `nimf-settings` from your preferred terminal, or from the Nimf indicator menu which appears in system tray area.

## See also

- [Nimf GitLab](https://gitlab.com/nimf-i18n/nimf)
