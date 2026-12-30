---
title: "Localization/Korean"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Localization/Korean"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 858819
updated: "2025-12-25"
---

# Localization/Korean

**Related articles**

- [Internationalization](../Localization.md)

This article describes how to set up a Korean language environment. It does not cover setting up Korean input on a [tty](../Getty.md).

## Fonts

- [adobe-source-han-sans-kr-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-kr-fonts) - Korean OpenType/CFF fonts
- [noto-fonts-cjk](https://archlinux.org/packages/?name=noto-fonts-cjk) - Google Noto CJK fonts
- [spoqa-han-sans](https://aur.archlinux.org/packages/spoqa-han-sans/) (AUR) - Source Han Sans customized by Spoqa
- [ttf-baekmuk](https://archlinux.org/packages/?name=ttf-baekmuk) - Collection of Korean TrueType fonts
- [ttf-d2coding](https://aur.archlinux.org/packages/ttf-d2coding/) (AUR) - D2Coding fixed width TrueType font made by Naver
- [ttf-nanum](https://aur.archlinux.org/packages/ttf-nanum/) (AUR) - Nanum series TrueType fonts
- [ttf-nanumgothic_coding](https://aur.archlinux.org/packages/ttf-nanumgothic_coding/) (AUR) - Nanum series fixed width TrueType fonts
- [ttf-kopub](https://aur.archlinux.org/packages/ttf-kopub/) (AUR)/[otf-kopub](https://aur.archlinux.org/packages/otf-kopub/) (AUR) - Korean TrueType/OpenType fonts by Korea Publisher Society
- [ttf-kopubworld](https://aur.archlinux.org/packages/ttf-kopubworld/) (AUR)/[otf-kopubworld](https://aur.archlinux.org/packages/otf-kopubworld/) (AUR) - Multilingual (Korean, Yethangul, Chinese extended, Japanese, Latin extended, Cyrillic, Arabic, Hebrew, Devanagari) TrueType/OpenType fonts by Korea Publisher Society
- [otf-pretendard](https://aur.archlinux.org/packages/otf-pretendard/) (AUR) - [Pretendard](https://github.com/orioncactus/pretendard), a Korean sans-serif font with Latin characters similar to Inter ([inter-font](https://archlinux.org/packages/?name=inter-font)) and Apple's San Francisco

## Locale

You should have `ko_KR.UTF-8` enabled in `/etc/locale.gen`. It is recommended that you always use a `.UTF-8` locale rather than the `ko_KR.EUC-KR` locale. For more information, read [locale](../Locale.md).

## Input methods

The following [input methods](../Input_method.md) are available for Korean:

- [fcitx5-hangul](https://archlinux.org/packages/?name=fcitx5-hangul) for [Fcitx5](../Fcitx5.md)
- [ibus-hangul](https://archlinux.org/packages/?name=ibus-hangul) for [IBus](../IBus.md)
- [scim-hangul](https://aur.archlinux.org/packages/scim-hangul/) (AUR) for [SCIM](../Smart_Common_Input_Method.md)
- *uim-byeoru* of [uim](../Uim.md)
- [Nimf](../Nimf.md)
- [#Nabi](Korean.md#nabi)

### Configuration

#### Fcitx5

[Fcitx5](../Fcitx5.md) is a modern Chinese/Japanese/Korean input method. Install the [fcitx5-hangul](https://archlinux.org/packages/?name=fcitx5-hangul) and [fcitx5-im](https://archlinux.org/groups/x86_64/fcitx5-im/) packages for Korean input and configuration respectively.

After installing Fcitx5-im, run `fcitx5-configtool`, select Add Input Method -> Deselect "Show Only Current Language" and add Hangul.

Lastly, add the following to `/etc/environment` for Fcitx5 to work across almost all apps:

```
GTK_IM_MODULE=fcitx
QT_IM_MODULE=fcitx
XMODIFIERS=@im=fcitx
```

#### Nabi

[Nabi](https://github.com/libhangul/nabi) is a standalone Korean input method, developed by Choe Hwanjin, offering many unique features, such as Yethangul support.

[Install](../Help/Reading.md#installation-of-packages) the [nabi-git](https://aur.archlinux.org/packages/nabi-git/) (AUR) package.

Once you have finished the installation, add the following to [xprofile](../Xprofile.md), [xinitrc](../Xinit.md#xinitrc), or `xsession`:

```
export XIM=nabi
export XIM_ARGS=
export XIM_PROGRAM="nabi"
export XMODIFIERS="@im=nabi"
export GTK_IM_MODULE=xim
export QT_IM_MODULE=xim
```

Once you restart the X session, nabi will autostart by default. The default Korean keyboard layout is Dubeolsik(두벌식). If you need a different Korean keyboard layout (e.g. Sebeolsik or Dubeolsik Yetgul), click on the system tray icon of nabi, and select a input method from the menu that pops up.

#### scim-hangul

[Install](../Help/Reading.md#installation-of-packages) [scim-hangul](https://aur.archlinux.org/packages/scim-hangul/) (AUR).

Now add the following to the user's `.xinitrc`, `.xprofile`, or `.xsession`:

```
export XMODIFIERS=@im=SCIM
export GTK_IM_MODULE="xim"
export QT_IM_MODULE="scim"
scim -d
```

> **Note:** The above environment variables differ slightly from the ones recommended in the [scim](../Smart_Common_Input_Method.md) article. We are adding `export GTK_IM_MODULE="xim"` instead of `GTK_IM_MODULE=”scim"`. This allows us to input Korean in applications such as Chrome and Chromium (though with issues discussed above), and to use backspace properly in GTK3 applications such as Gedit.

#### uim-byeoru

Follow the instructions in [User:Isaac914/uim](https://wiki.archlinux.org/title/User:Isaac914/uim) to install uim and to get it running. Return to this section after uim is installed and running as the default input method.

Open the uim preferences window by running :

```
$ uim-pref-gtk (Or, uim-pref-gtk3/uim-pref-qt4)
```

Within global settings, check on the *Specify default IM* checkbox. Then, set *Byeoru* as default. You may also want to disable input methods that you do not plan on using by clicking on the 'edit' button. If you want to quickly switch between Korean and other languages (other than English), check the *enable IM switching by hotkey* checkbox, and set a hotkey to switch between enabled IMEs.

When you are done with the global preferences, find *Byeoru* in the tree menu on the left side of the preferences window. From there, you can set the Korean keyboard layout you want to use (e.g. `3 beol`), specify the korean/Hanja dictionary that Byeoru will use, and other miscellaneous settings. Then, click on *Byeoru Keybinding 1* in the tree menu. Set the hotkey you want to use to enable/disable Byeoru. Most Korean users use `Ctrl+space` or `shift+space`.

> **Note:** If you want to use the right `Alt` key to switch from Korean to English and vice versa, go to the [#Using the Right alt key to switch input methods](Korean.md#using-the-right-alt-key-to-switch-input-methods) section.

If all went properly, you should now be able to use UIM-byeoru to type in Korean.

## Troubleshooting

> **The factual accuracy of this article or section is disputed.** **Reason:** These issues were apparently experienced November 2014, they should be rechecked, reported to upstream if still present and their bug report linked here. (Discuss in [Talk:Localization/Korean](https://wiki.archlinux.org/title/Talk:Localization/Korean))

- **[IBus](../IBus.md)**: As of November 2014, IBus sometimes does not recognize user-set hotkeys for IM switching. This means that you may need to click on the IBus systray icon every time to want to switch input methods.

- **[uim](../Uim.md)**: *uim-byeoru* may cause [Opera](../List_of_applications/Internet/web-browsers.md#proprietary-chromium-spin-offs) to crash.

- **scim**: scim-hangul, as of November 2014, has issues with Google Chrome and [Chromium](../Chromium.md) web browsers. With the default environment variables, you cannot input Korean in Google Chrome or Chromium. scim also causes problems in Gedit as of November 2014. When scim-hangul is active, pressing `backspace` does not work properly. A workaround for both these issues will be explained in [#scim-hangul](Korean.md#scim-hangul). However, even with this workaround applied, Chrome/Chromium users may find that the preedit string disappears when the spacebar or any other modifier key is pressed. *There is currently no known workaround for this issue.*

- **fcitx**: Fcitx-hangul has issues with Google Chrome and Chromium. Some users have reported that fcitx only recognizes Google Chrome/Chromium's URL bar as an input window only after their themes have been changed.

- **nabi**: [nabi-git](https://aur.archlinux.org/packages/nabi-git/) (AUR) is a standalone Korean input method that is being developed by Choehwanjin. Nabi provides many unique features, such as Yethangul support. If you only need to use Korean and English input, you may want to install nabi. Currently, nabi causes an issue with chromium. When you press the spacebar, the preedit string will be placed after the space, causing your input to look like this: `한 글입력 에문제 가있습니다`

#### Libreoffice

In some cases, Libreoffice will not take Korean input from any input method. To resolve this issue, try adding `export OOO_FORCE_DESKTOP="gnome"` to `.xinitrc`, `.xprofile`, or `.xsession`.

## Tips and tricks

### Using the Right alt key to switch input methods

#### On X11

You can use the right `Alt` key (e.g. '한/영키') to switch between Input methods if you are using uim, scim, or nabi. To do this, add the following lines **after** the environment variables that start your input method:

`~/.xprofile`
```
xmodmap -e 'remove mod1 = Alt_R'
xmodmap -e 'keycode 108 = Hangul'
xmodmap -e 'remove control = Control_R'
xmodmap -e 'keycode 105 = Hangul_Hanja'
```

Then, in the settings of your input method, add the right `Alt` key as a hotkey to switch IMEs. The right `Alt` key has been remapped to a non-modifier key called "Hangul". The script above also allows you to use the right `Ctrl` key (e.g. '한자키') to activate Hanja input. The right `Ctrl` key should also have been remapped to "Hangul_Hanja". Add this key as a Hanja hotkey within the settings of your input method. If adding that to your `.xprofile` or `.xinitrc` file did not work, create a script containing those four lines and set it to auto execute when your desktop environment starts up.

#### On Wayland

On Wayland, `xmodmap` does not work because it is only intended for X11. Instead, [keyd](https://archlinux.org/packages/?name=keyd) can be configured to map the keys instead.

`/etc/keyd/default.conf`
```
[ids]
*

[main]
rightalt = hangeul
rightcontrol = hanja
```

Then [enable](../Help/Reading.md#control-of-systemd-units) the `keyd.service`.
