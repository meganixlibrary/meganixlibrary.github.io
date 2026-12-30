---
title: "Plymouth"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Plymouth"
license: "GFDL-1.3-or-later"
categories: ["Bootsplash"]
revision: 887654
updated: "2026-10-12"
---

# Plymouth

**Related articles**

- [Silent boot](Silent_boot.md)

[Plymouth](https://www.freedesktop.org/wiki/Software/Plymouth) is a project from Fedora and now listed among the [freedesktop.org's official resources](https://www.freedesktop.org/wiki/Software/#graphicsdriverswindowsystemsandsupportinglibraries) providing a flicker-free graphical boot process. It relies on [kernel mode setting](Kernel_mode_setting.md) (KMS) to set the native resolution of the display as early as possible, then provides an eye-candy splash screen leading all the way up to the login manager.

## Preparation

*Plymouth* primarily uses KMS to display graphics, but on UEFI systems it can utilize the EFI framebuffer.

If you have neither KMS nor a framebuffer, *Plymouth* will fall back to text-mode.

## Installation

Plymouth can be [installed](Help/Reading.md#installation-of-packages) with the [plymouth](https://archlinux.org/packages/?name=plymouth) package.

By default, Plymouth logs the boot messages into `/var/log/boot.log`, and does not show the graphical splash screen.

- If you want to see the splash screen, append `splash` to the [kernel parameters](Kernel_parameters.md).
- If you want [silent boot](Silent_boot.md), append `quiet` too.
- If you want to disable the logging, append `plymouth.boot-log=/dev/null`. Alternatively, add `plymouth.nolog` which also disables console redirection.

To start Plymouth on early boot, you must configure your [initramfs](Arch_boot_process.md#initramfs) generator to create images including Plymouth.

### mkinitcpio

Add `plymouth` to the `HOOKS` array in [mkinitcpio.conf](Mkinitcpio.md#configuration).

`/etc/mkinitcpio.conf`
```
HOOKS=(... plymouth ...)
```

If you are using the `systemd` hook, it must be before `plymouth`.

Furthermore make sure you place `plymouth` before the `encrypt` or `sd-encrypt` hook if your system is encrypted with dm-crypt.

Finally, [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

### dracut

After installing Plymouth, [dracut](Dracut.md) will automatically detect it and add it to your initramfs images. If autodetection fails, you can force dracut to include Plymouth by adding the following line to your dracut configuration:

`/etc/dracut.conf.d/myflags.conf`
```
add_dracutmodules+=" plymouth "
```

### Booster

Starting with version 0.13, [Booster](Booster.md) supports `plymouth` and can be enabled by adding the following line to your Booster configuration:

`/etc/booster.yaml`
```
enable_plymouth: true
```

## Configuration

Plymouth can be configured in file `/etc/plymouth/plymouthd.conf`. You can see the default values in `/usr/share/plymouth/plymouthd.defaults`.

### Changing the theme

Plymouth comes with a selection of themes:

1. **BGRT**: A variation of Spinner that keeps the OEM logo if available (BGRT stands for Boot Graphics Resource Table)
2. **Fade-in**: "Simple theme that fades in and out with shimmering stars"
3. **Glow**: "Corporate theme with pie chart boot progress followed by a glowing emerging logo"
4. **Script**: "Script example plugin" (Despite the description seems to be a quite nice Arch logo theme)
5. **Solar**: "Space theme with violent flaring blue star"
6. **Spinner**: "Simple theme with a loading spinner"
7. **Spinfinity**: "Simple theme that shows a rotating infinity sign in the center of the screen"
8. **Tribar**: "Text mode theme with tricolor progress bar"
9. **Text**: "Text mode theme with tricolor progress bar"
10. **Details**: "Verbose fallback theme"

Arch sets the default theme to **bgrt**[\[1\]](https://gitlab.archlinux.org/archlinux/packaging/packages/plymouth/-/blob/12df42855251af1d5f6e380968d3e2b51600c14d/PKGBUILD#L65-66). This can be confirmed by running:

```
$ plymouth-set-default-theme
```

The theme can be changed by editing the configuration file:

`/etc/plymouth/plymouthd.conf`
```
[Daemon]
Theme=theme
```

or by running:

```
# plymouth-set-default-theme -R theme
```

Every time a theme is changed, the [initramfs](Arch_boot_process.md#initramfs) must be rebuilt. The `-R` option ensures that it is rebuilt (otherwise [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation) manually).

### Install new themes

You can install other themes from [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). [\[2\]](https://aur.archlinux.org/packages?K=plymouth-theme-), alternatively [plymouth-kcm](https://archlinux.org/packages/?name=plymouth-kcm) provides integration into KDE Plasma's settings and offers themes not available on the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

All currently installed themes can be listed by using this command:

```
$ plymouth-set-default-theme -l
```

or:

`$ ls /usr/share/plymouth/themes`
```
bgrt  details  fade-in  glow  script  solar  spinfinity  spinner  text  tribar
```

Consider using community supported [arch plymouth theme](https://github.com/mrtxee/arch-plymouth-themes).

### Show delay

Plymouth has a configuration option to delay the splash screen:

`/etc/plymouth/plymouthd.conf`
```
[Daemon]
ShowDelay=5
```

On systems that boot quickly, you may only see a flicker of your splash theme before your DM or login prompt is ready. You can set `ShowDelay` to an interval (in seconds) longer than your boot time to prevent this flicker and only show a blank screen. The default is 0 seconds, so you should not need to change this to a different value to see your splash earlier during boot.

### HiDPI

Edit the configuration file:

`/etc/plymouth/plymouthd.conf`
```
[Daemon]
DeviceScale=an-integer-scaling-factor
```

and [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

## Tips and tricks

### Show boot messages

During boot you can switch to boot messages by pressing the `Esc` key.

### Smooth transition

[GDM](GDM.md) supports *smooth transition* out of the box.

### Preview themes

The currently configured theme can be previewed by running this command in your [getty](Getty.md)[\[3\]](https://ubuntuhandbook.org/index.php/2022/10/replace-manufacturer-ubuntu/):

```
# plymouthd; plymouth --show-splash; sleep 5; plymouth --quit
```

> **Note:** The execution as a chained command including a `sleep` invocation allows to return control to the user after the defined delay; **do not remove it**.

### Change background image

You can add a background image for two-step-based themes (such as spinner and bgrt). Just place your desired image into `/usr/share/plymouth/themes/spinner/background-tile.png`. Do not forget to regenerate the initramfs once the theme changed.

### Missing BGRT image

In case you are using the BGRT theme but the UEFI does not provide a vendor logo, you can place a fallback image into `/usr/share/plymouth/themes/spinner/bgrt-fallback.png` to show it instead.

Alternatively, set the following to keep the firmware background:

`/etc/plymouth/plymouthd.conf`
```
UseFirmwareBackground=true
```

### Slow down boot to show the full animation

On systems with a very fast boot time, it might be necessary to add a delay to `plymouth-quit.service` with a [drop-in snippet](Systemd.md#drop-in-files) containing `ExecStartPre=/usr/bin/sleep 5` if showing the whole animation is desired. See [this reddit post](https://old.reddit.com/r/archlinux/comments/u5fjbi/how_do_i_make_my_boot_time_slower/).

Alternatively, it is possible to use a new systemd service starting at the same time as plymouth and waiting the whole duration needed for the animation. This method will ensure that inconsistencies in the boot time will not be perceived, as it is not time added **after** the animation but a delay running **during** the animation.

`/etc/systemd/system/plymouth-wait-for-animation.service`
```
[Unit]
Description=Waits for Plymouth animation to finish
Before=plymouth-quit.service display-manager.service

[Service]
Type=oneshot
ExecStart=/usr/bin/sleep duration_of_your_animation

[Install]
WantedBy=plymouth-start.service
```

Then [enable](Help/Reading.md#control-of-systemd-units) the service.

> **Note:** None of the previous methods will work if you are starting Plymouth from initramfs.

### Using SimpleDRM

On devices using UEFI, Plymouth uses the SimpleDRM driver by default to display the boot splash on the UEFI framebuffer. This allows the boot splash to appear on faster machines where loading the GPU driver takes too long (for example, [systems with AMD GPUs](https://hansdegoede.dreamwidth.org/28552.html)), and also removes any flicker between the motherboard splash screen and Plymouth.

On old UEFI systems where efifb does not come up in native mode, but rather in 640x32, 800x600 or 1024x768, Plymouth will not use SimpleDRM by default.

> **Warning:** When using this method, secondary monitors will not turn on during the boot process. If you use a docked laptop, the password prompt for full disk encryption may not be visible.

To disable SimpleDRM, append `plymouth.use-simpledrm=0` to your [kernel parameters](Kernel_parameters.md). See [Plymouth issue 264](https://gitlab.freedesktop.org/plymouth/plymouth/-/issues/264) for more information about this option.

### Activating numlock on bootup

> **This article or section is a candidate for merging with [Activating numlock on bootup](Activating_numlock_on_bootup.md).** **Notes:** There is a dedicated page to this topic. (Discuss in [Talk:Plymouth](https://wiki.archlinux.org/title/Talk:Plymouth))

Plymouth loads [xkb](X_keyboard_extension.md) options from `/etc/vconsole.conf`. You can enable numeric keypad for password input.

`/etc/vconsole.conf`
```
KEYMAP=layout
XKBLAYOUT=layout
XKBOPTIONS="numpad:mac"
```

> **Note:** NumLock key will not work with `numpad:mac`. The numeric keypad always enters digits.

## Troubleshooting

### Disable with kernel parameters

If you experience problems during boot, you can temporary disable Plymouth with the following [kernel parameters](Kernel_parameters.md):

```
plymouth.enable=0 disablehooks=plymouth
```

### Debugging

To write debug output into `/var/log/plymouth-debug.log`, add the following kernel parameter:

```
plymouth.debug
```

### Password prompt does not update

When using `systemd` instead of `udev` hooks in [Mkinitcpio](Mkinitcpio.md), the password prompt may not update on themes that handle it via Plymouth scripting.

You can try switching to development version [plymouth-git](https://aur.archlinux.org/packages/plymouth-git/) (AUR) or using substitutes from [Mkinitcpio#Common hooks](Mkinitcpio.md).

### Display is not centered

Certain themes may have trouble centering the display when there is more than one monitor enabled during boot.

You can use [Kernel mode setting#Forcing modes](Kernel_mode_setting.md#forcing-modes) to disable specific monitors.

## See also

- [Original specification](https://fedoraproject.org/wiki/Features/BetterStartup)
- [Related forum thread](https://bbs.archlinux.org/viewtopic.php?id=81406)
- [Gentoo:Plymouth/Theme creation](https://wiki.gentoo.org/wiki/Plymouth/Theme_creation)
