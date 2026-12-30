---
title: "Localization/Simplified Chinese"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Localization/Simplified_Chinese"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 866033
updated: "2026-02-17"
---

# Localization/Simplified Chinese

**Related articles**

- [Localization/Chinese](Chinese.md)
- [Localization (正體中文)/Traditional Chinese (正體中文)](https://wiki.archlinux.org/title/Localization_%28%E6%AD%A3%E9%AB%94%E4%B8%AD%E6%96%87%29/Traditional_Chinese_%28%E6%AD%A3%E9%AB%94%E4%B8%AD%E6%96%87%29)
- [Installation guide](https://wiki.archlinux.org/title/Installation_guide)
- [General recommendations](../General_recommendations.md)

According to "[The Arch Way](https://wiki.archlinux.org/title/Arch_terminology#The_Arch_Way)": We cannot configure everything for you, because "Preferences and needs are different for everyone", but we will try to ensure the configuration to be convenient and simple. In fact, it is even easier than some Chinese versions of Linux.

This article provides Chinese cultural guidance for various common software as much as possible. But in practical applications, you may encounter all kinds of issues. Do not be discouraged when you are in trouble. Solving problems is a pleasure in itself. You can seek help through various platforms:

- [Google](https://www.google.com/ncr) and other search engines
- [Arch official forum](https://bbs.archlinux.org/)
- [Ubuntu Chinese Forum Unix-like OS area](https://forum.ubuntu.org.cn/viewforum.php?f=105)
- [IRC channel: #archlinux-cn](ircs://irc.libera.chat/archlinux-cn)

## Basic Chinese support

To properly display Chinese, you must set the [locale](../Locale.md) correctly and install the appropriate Chinese fonts.

### locale settings

#### Install Chinese locale

In Linux, locales are used to set up different environments for running programs. Commonly used Chinese locales are (the most intuitive is the number of words that can be displayed):

```
zh_CN.GB2312
zh_CN.GBK
zh_CN.GB18030
zh_CN.UTF-8
zh_TW.BIG-5
zh_TW.UTF-8
```

It is recommended to use UTF-8 locale. You need to modify `/etc/locale.gen` to set the locales that can be used in the system (erase the comment symbol "`#`" before the corresponding item):

`/etc/locale.gen`
```
en_US.UTF-8 UTF-8
zh_CN.UTF-8 UTF-8
```

After executing `locale-gen`, the selected locales can be used in the system. You may use `locale` to view the currently used locale(s), and `locale -a` to view the currently available locales.

#### Enable Chinese locales

> **Warning:** Globally setting Chinese locales in `/etc/locale.conf` will cause tty to display garbled texts due to the [tty glyph limitation of Linux kernel](https://unix.stackexchange.com/questions/273061/273063#273063). To properly display Chinese characters under tty, install and [configure](https://zhcon.sourceforge.net/faq.html#faq1) [zhcon](https://aur.archlinux.org/packages/zhcon/) (AUR).

##### Set the global default locale to English (optional)

To avoid the tty garbled text issue mentioned above, globally set the [LANG locale](../Locale.md#lang-default-locale) to `en_US.UTF-8`:

`/etc/locale.conf`
```
LANG=en_US.UTF-8
```

##### User-specific locales

You may set your own user [environment variables](../Environment_variables.md).

##### Set Chinese locales for graphical interfaces

It is not recommended to set a global Chinese locale in `/etc/locale.conf` because it causes any tty to display garbled characters.

As mentioned earlier, Chinese locale can be set separately in [startup files](https://wiki.archlinux.org/title/Startup_files#On_Xorg_startup). Prepend the following two lines to one of the two files (if you are not sure which file to use, prepend to both):

```
export LANG=zh_CN.UTF-8
export LANGUAGE=zh_CN:en_US
```

> **Note:**
> - If using `~/.xinitrc`, make sure to place additions above any `exec` line for them to take effect.
> - This method is suitable for [SLiM](../SLiM.md) users or for people who do not use a graphical login interface (aka greeter). [GDM](../GDM.md) and [SDDM](../SDDM.md) users can configure the display language in [GNOME](../GNOME.md) or [KDE](../KDE.md) settings.
> - It is not recommended to override all locale settings with a global `export LC_ALL`. `LC_ALL` should be reserved for diagnostic debugging purposes only. `LC_ALL` will bring unnecessary difficulties for diagnosing language settings issues.

### Chinese fonts

#### Install fonts

In addition to locales, Chinese fonts are also required.

Commonly used free (GPL or compatible copyright) Chinese fonts include:

- [adobe-source-han-sans-cn-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-cn-fonts)
- [adobe-source-han-serif-cn-fonts](https://archlinux.org/packages/?name=adobe-source-han-serif-cn-fonts)
- [noto-fonts-cjk](https://archlinux.org/packages/?name=noto-fonts-cjk)
- [wqy-microhei](https://archlinux.org/packages/?name=wqy-microhei)
- [wqy-microhei-lite](https://archlinux.org/packages/?name=wqy-microhei-lite)
- [wqy-bitmapfont](https://archlinux.org/packages/?name=wqy-bitmapfont)
- [wqy-zenhei](https://archlinux.org/packages/?name=wqy-zenhei)
- [ttf-arphic-ukai](https://archlinux.org/packages/?name=ttf-arphic-ukai)
- [ttf-arphic-uming](https://archlinux.org/packages/?name=ttf-arphic-uming)

> **This article or section is out of date.** **Reason:** The `~/.fonts` path is deprecated. It may be preferable to link to [Fonts#Manual installation](../Fonts.md#manual-installation) instead of duplicating information regarding font paths here. (Discuss in [Talk:Localization/Simplified Chinese](https://wiki.archlinux.org/title/Talk:Localization/Simplified_Chinese))

System fonts will be installed to `/usr/share/fonts` by default. If you do not have root authority or plan to use certain fonts yourself, you can directly copy these fonts to `~/.fonts` (or its subdirectories) and add the path to `/etc/fonts/local.conf`. For details, go over the following chapters.

See also: [\[1\]](http://wiki.debian.org.hk/w/Where_can_I_find_fonts_for_GNU/Linux)

#### Chinese fonts configuration

##### fontconfig settings

The setting file of fontconfig is `~/.config/fontconfig/fonts.conf` (user) or `/etc/fonts/conf.d` (global). It is recommended to modify the former.

For Chinese fonts settings, see [Fonts (简体中文)](https://wiki.archlinux.org/title/Fonts_%28%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87%29) and [Font configuration (简体中文)](https://wiki.archlinux.org/title/Font_configuration_%28%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87%29).

[Font Configuration (简体中文)/Chinese (简体中文)](https://wiki.archlinux.org/title/Font_Configuration_%28%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87%29/Chinese_%28%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87%29) provides a demonstration of Chinese fontconfig.

See also:

- [fontconfig 用户手册](http://www.chinalinuxpub.com/read.php?wid=634) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2022-09-21—HTTP 404\]
- [Debian 中文支持](http://wiki.linux.org.hk/w/Make_Debian_support_Chinese)
- [Fontconfig wiki page](https://web.archive.org/web/20070219091008/http://www.higherorder.org/wiki/Fontconfig)

##### Chinese characters displayed as variant (Japanese) glyphs

After installing Noto Sans CJK [adobe-source-han-sans-otc-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-otc-fonts) (Source Han Sans, lit. Siyuan Bold), or Noto Serif CJK [adobe-source-han-serif-otc-fonts](https://archlinux.org/packages/?name=adobe-source-han-serif-otc-fonts) (Source Han Serif, lit. Siyuan Song), in some cases (framework undefined area), rendered Chinese characters do not match the standard form, such as 门, 关, and 复.

This is because different default fonts can be set in each program, such as Arial or Tahoma, and the attributes of these fonts are controlled by [fontconfig](../Font_configuration.md). The order of use is based on the regional code and the default order of A-Z. Since `ja-JP` is before `zh_{CN,HK,SG,TW}`, Japanese fonts are used first.

> **Tip:** Fonts can be set separately in Chromium/Chrome/Firefox browser settings, for example, adjust the font option to Noto xxx CJK SC.

You can use the following methods to solve the issue (taking simplified Chinese as an example):

- Make sure your desktop environment is using a correct locale setting. For example, [KDE may misconfigure its own locale config file](../KDE/troubleshooting.md#plasma-desktop-does-not-respect-localelanguage-settings) and you should fix that.
- Only install fonts that follows Simplified Chinese standard. For Noto CJK fonts this means to only install the CN variant, which are Noto Sans CJK CN and Noto Serif CJK CN, [adobe-source-han-sans-cn-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-cn-fonts) and [adobe-source-han-serif-cn-fonts](https://archlinux.org/packages/?name=adobe-source-han-serif-cn-fonts), or [noto-fonts-sc](https://aur.archlinux.org/packages/noto-fonts-sc/) (AUR).
- Add `LANG=zh_CN.UTF-8` to `locale.conf` to set Simplified Chinese as the default language. Since the [Locale](../Locale.md) is defined for CJK priority, the default priority is ignored.
- Manually adjust the priority so that the Chinese fonts are set before the Japanese fonts. [\[2\]](https://tieba.baidu.com/p/4879946717):

Create a file under `/etc/fonts/conf.d/` or `/etc/fonts/conf.avail/`, such as `64-language-selector-prefer.conf`, or modify or create `~/.config/fontconfig/fonts.conf` (only effective for the user):

If [noto-fonts-cjk](https://archlinux.org/packages/?name=noto-fonts-cjk) is installed, write:

```
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <alias>
    <family>sans-serif</family>
    <prefer>
      <family>Noto Sans</family>
      <family>Noto Sans CJK SC</family>
      <family>Noto Sans CJK TC</family>
      <family>Noto Sans CJK JP</family>
    </prefer>
  </alias>
  <alias>
    <family>serif</family>
    <prefer>
      <family>Noto Serif</family>
      <family>Noto Serif CJK SC</family>
      <family>Noto Serif CJK TC</family>
      <family>Noto Serif CJK JP</family>
    </prefer>
  </alias>
  <alias>
    <family>monospace</family>
    <prefer>
      <family>Noto Sans Mono</family>
      <family>Noto Sans Mono CJK SC</family>
      <family>Noto Sans Mono CJK TC</family>
      <family>Noto Sans Mono CJK JP</family>
    </prefer>
  </alias>
</fontconfig>
```

If you have installed [adobe-source-han-sans-otc-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-otc-fonts):

```
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <alias>
    <family>sans-serif</family>
    <prefer>
      <family>Source Han Sans SC</family>
      <family>Source Han Sans TC</family>
      <family>Source Han Sans HW</family>
      <family>Source Han Sans K</family>
    </prefer>
  </alias>
  <alias>
    <family>monospace</family>
    <prefer>
      <family>Source Han Sans SC</family>
      <family>Source Han Sans TC</family>
      <family>Source Han Sans HW</family>
      <family>Source Han Sans K</family>
    </prefer>
  </alias>
</fontconfig>
```

Note that if you create an xml file under `/etc/fonts/conf.avail`, for example:

```
# ln -s /etc/fonts/conf.avail/64-language-selector-prefer.conf /etc/fonts/conf.d/64-language-selector-prefer.conf
```

you have to update the font cache to take effect:

```
# fc-cache -fv
```

Execute the following command to check. If `NotoSansCJK-Regular.ttc: "Noto Sans CJK SC" "Regular"` appears, the settings are successfully applied:

```
# fc-match -s | grep 'Noto Sans CJK'
```

### Chinese input method

Commonly used Chinese input method frameworks are [IBus](../IBus.md), [fcitx5](../Fcitx5.md) and [scim](../Smart_Common_Input_Method.md). For specific installation and configuration, please refer to the respective articles.

> **Note:** SCIM current lacks maintenance and is therefore not recommended.

## Terminal Chinese support

### Boot loader Chinese support

See [GRUB2 (简体中文)](https://wiki.archlinux.org/title/GRUB2_%28%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87%29).

## Cultural configuration in software

### Firefox

Simplified Chinese installation: [firefox-i18n-zh-cn](https://archlinux.org/packages/?name=firefox-i18n-zh-cn)。

Traditional Chinese installation: [firefox-i18n-zh-tw](https://archlinux.org/packages/?name=firefox-i18n-zh-tw)。

### Libreoffice

Simplified Chinese installation: [libreoffice-fresh-zh-cn](https://archlinux.org/packages/?name=libreoffice-fresh-zh-cn) or [libreoffice-still-zh-cn](https://archlinux.org/packages/?name=libreoffice-still-zh-cn).

Traditional Chinese installation: [libreoffice-fresh-zh-tw](https://archlinux.org/packages/?name=libreoffice-fresh-zh-tw) or [libreoffice-still-zh-cn](https://archlinux.org/packages/?name=libreoffice-still-zh-cn).

### PDF reader

Most PDF viewers already support Chinese. However, for [poppler](https://archlinux.org/packages/?name=poppler)-based readers and image processing tools that can handle PDF files, [poppler-data](https://archlinux.org/packages/?name=poppler-data) needs to be installed.

### Java

For Sun [Java](../Java.md) users, create a `fallback` directory under `/opt/java/jre/lib/fonts`, then link or copy several Chinese fonts to the directory to allow java programs to display Chinese correctly. For example, if [jre](https://aur.archlinux.org/packages/jre/) (AUR) and [opendesktop-fonts](https://archlinux.org/packages/?name=opendesktop-fonts) have been installed, use the following command:

```
# ln -s /usr/share/fonts/TTF/odosung.ttc /opt/java/jre/lib/fonts/fallback/
# cd /opt/java/jre/lib/fonts/fallback/
# mkfontdir
# mkfontscale
```

### vim

If the locale is utf8-encoded, using [vim](../Vim.md) to open other Chinese encoded files may be garbled. The following settings need to be made in `~/.vimrc`:

`~/.vimrc`
```
...
set fileencodings=utf8,cp936,gb18030,big5
...
```

### Chinese video subtitles

#### MPlayer

To allow [MPlayer](../MPlayer.md) to display Chinese subtitles correctly, the key is to make sure the encoding of the subtitle file is consistent with the encoding used in mplayer's configurations. If the subtitle file is encoded as gbk, use `subcp=cp936`; If the subtitle file is encoded as utf-8, use `subcp=utf8`. If the subtitle file is encoded as utf-8 and set to `subcp=cp936`, some garbled characters will appear. Another simpler method is to set to `subcp=enca:zh:ucs-2`, so that enca is responsible for the encoding and display of subtitles.

Modify `~/.mplayer/config`:

`~/.mplayer/config`
```
font='文泉驿正黑'
subcp=enca:zh:ucs-2
```

Use the following command to manually load subtitles:

```
$ mplayer xxxxx.avi -sub xxxxx.srt
```

If a graphical front end (such as [SMPlayer](../MPlayer.md#smplayer-no-video-issue)) is used, it will work as long as you set the default subtitle encoding and font in the settings dialog box.

#### xine

Xine can also display Chinese subtitles, but you need to make your own Chinese fonts. For details, please refer to [\[3\]](https://forum.ubuntu.org.cn/about2760.html).

#### gstreamer

In totem 1.4.0, since gstreamer0.10 is used, it should be able to automatically load srt subtitles with the same name.

### LaTeX

You need to install CJK packages and the appropriate fonts. For details, please refer to [\[4\]](https://www.ctex.org).

## Garbled problem

The basic principle to avoid garbled characters is to use utf-8 instead of gbk/gb2312.

For troubleshooting instructions see [Character encoding#Troubleshooting](../Character_encoding.md#troubleshooting).

## Translation software

- [stardict](https://archlinux.org/packages/?name=stardict): StarDict.
- [sdcv](https://archlinux.org/packages/?name=sdcv): command line StarDict.
- [ydcv](https://aur.archlinux.org/packages/ydcv/) (AUR): Youdao dictionary on the command line.
- [youdao-dict](https://aur.archlinux.org/packages/youdao-dict/) (AUR): Youdao dictionary (graphic interface), screen word translation.
- [GoldenDict](../GoldenDict.md): There is no dictionary by default, you can download the corresponding dictionary package (supports Babylon's thesaurus format `.BGL`, StarDict no longer maintained thesaurus format (`.ifo`/`.dict`/`.idx`/`.syn`), [dictd](../Dictd.md) words Library format (`.index`/`.dict`(`.dz`), ABBYY Lingvo's thesaurus format (`.dsl`/`.lsa`/`.dat`), mdict's thesaurus format, etc. The thesaurus files of these dictionaries can be downloaded and imported on the Internet Use of [GoldenDict](../GoldenDict.md) (may have copyright issues).
- [moedict](https://aur.archlinux.org/packages/moedict/) (AUR): A multi-platform Chinese dictionary. In addition to Chinese characters, words, idioms, etc., it also contains Hakka, Hokkien, simple foreign language translations, stroke order writing, etc. [moedict online address](https://www.moedict.tw/%E8%90%8C)
- [linedict](https://aur.archlinux.org/packages/linedict/) (AUR): An online English-Chinese dictionary that gets results by crawling Youdao translation webpage, some support English-Chinese translation, imitating [dmenu](../Dmenu.md) to display the results at the top of the screen. It is rather easy to use. The API used by [ydcv](https://aur.archlinux.org/packages/ydcv/) (AUR) has expired, and the new API is free to use the frequency limit, so [linedict](https://aur.archlinux.org/packages/linedict/) (AUR) is a good alternative.
