---
title: "GRUB/Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB/Tips_and_tricks"
license: "GFDL-1.3-or-later"
categories: ["Boot loaders"]
revision: 885758
updated: "2026-09-16"
---

# GRUB/Tips and tricks

## Alternative installation methods

### Install to external USB stick

#### BIOS

Assume your USB stick's first partition is FAT32 and its partition is /dev/sdy1

```
# mount --mkdir /dev/sdy1 /mnt/usb
# grub-install --target=i386-pc --debug --boot-directory=/mnt/usb/boot /dev/sdy
# grub-mkconfig -o /mnt/usb/boot/grub/grub.cfg
```

Optionally backup configuration files of `grub.cfg`:

```
# mkdir -p /mnt/usb/etc/default
# cp /etc/default/grub /mnt/usb/etc/default
# cp -a /etc/grub.d /mnt/usb/etc
```

```
# sync; umount /mnt/usb
```

#### EFI

For removable installations you have to use `--removable` and specify both `--boot-directory` and `--efi-directory`. [\[1\]](https://www.gnu.org/software/grub/manual/grub/html_node/Installing-GRUB-using-grub_002dinstall.html#Installing-GRUB-using-grub_002dinstall)

```
# grub-install --target=x86_64-efi --bootloader-id=GRUB --efi-directory=/mnt/usb --boot-directory=/mnt/usb/boot --removable
```

### Install to partition or partitionless disk

> **Warning:** GRUB **strongly discourages** installation to a partition boot sector or a partitionless disk as GRUB Legacy or Syslinux does. This setup is prone to breakage, especially during updates, and is **not supported** by the Arch developers.

To set up grub to a partition boot sector, to a partitionless disk (also called superfloppy) or to a floppy disk, run (using for example `/dev/sdaX` as the `/boot` partition):

```
# chattr -i /boot/grub/i386-pc/core.img
# grub-install --target=i386-pc --debug --force /dev/sdaX
# chattr +i /boot/grub/i386-pc/core.img
```

> **Note:**
> - `/dev/sdaX` used for example only.
> - `--target=i386-pc` instructs `grub-install` to install for BIOS systems only. It is recommended to always use this option to remove ambiguity in *grub-install*.

You need to use the `--force` option to allow usage of blocklists and should not use `--grub-setup=/bin/true` (which is similar to simply generating `core.img`).

`grub-install` will give out warnings like which should give you the idea of what might go wrong with this approach:

```
/sbin/grub-setup: warn: Attempting to install GRUB to a partitionless disk or to a partition. This is a BAD idea.
/sbin/grub-setup: warn: Embedding is not possible. GRUB can only be installed in this setup by using blocklists.
                        However, blocklists are UNRELIABLE and their use is discouraged.
```

Without `--force` you may get the below error and `grub-setup` will not setup its boot code in the partition boot sector:

```
/sbin/grub-setup: error: will not proceed with blocklists
```

With `--force` you should get:

```
Installation finished. No error reported.
```

The reason why `grub-setup` does not by default allow this is because in case of partition or a partitionless disk is that GRUB relies on embedded blocklists in the partition bootsector to locate the `/boot/grub/i386-pc/core.img` file and the prefix directory `/boot/grub`. The sector locations of `core.img` may change whenever the file system in the partition is being altered (files copied, deleted etc.). For more info, see <https://bugzilla.redhat.com/show_bug.cgi?id=728742> and <https://bugzilla.redhat.com/show_bug.cgi?id=730915>.

The workaround for this is to set the immutable flag on `/boot/grub/i386-pc/core.img` (using `chattr` command as mentioned above) so that the sector locations of the `core.img` file in the disk is not altered. The immutable flag on `/boot/grub/i386-pc/core.img` needs to be set only if GRUB is installed to a partition boot sector or a partitionless disk, not in case of installation to MBR or simple generation of `core.img` without embedding any bootsector (mentioned above).

Unfortunately, the `grub.cfg` file that is created will not contain the proper UUID in order to boot, even if it reports no errors. see <https://bbs.archlinux.org/viewtopic.php?pid=1294604#p1294604>. In order to fix this issue, mount your root partition:

```
# mount /dev/sdxy /mnt
```

Mount your boot partition (if applicable):

```
# mount /dev/sdxz /mnt/boot
```

Then *arch-chroot* into it:

```
# arch-chroot -S /mnt
```

Now, install [linux](https://archlinux.org/packages/?name=linux), then:

```
# grub-mkconfig -o /boot/grub/grub.cfg
```

### Generate core.img alone

To populate the `/boot/grub` directory and generate a `/boot/grub/i386-pc/core.img` file **without** embedding any GRUB bootsector code in the MBR, post-MBR region, or the partition bootsector, add `--grub-setup=/bin/true` to `grub-install`:

```
# grub-install --target=i386-pc --grub-setup=/bin/true --debug /dev/sda
```

> **Note:**
> - `/dev/sda` used for example only.
> - `--target=i386-pc` instructs `grub-install` to install for BIOS systems only. It is recommended to always use this option to remove ambiguity in grub-install.

You can then chainload GRUB's `core.img` from GRUB Legacy or syslinux as a Linux kernel or as a multiboot kernel (see also [Syslinux#Chainloading](../Syslinux.md#chainloading)).

## GUI configuration tools

- **grub-customizer** — GTK customizer for GRUB or BURG
  <https://launchpad.net/grub-customizer> || [grub-customizer](https://aur.archlinux.org/packages/grub-customizer/) (AUR)

## Drop-in configuration

> **This article or section is a candidate for merging with [GRUB#Configuration](configuration.md).**
>
> **Notes:**
> - Editing drop-ins instead of the main config has precedent on the wiki.
> - Have to check out Arch's PKGBUILD of GRUB to even know that Arch patches grub-mkconfig in this way.
> - Unnecessarily obscure.
>
> (Discuss in [Talk:GRUB/Tips and tricks](https://wiki.archlinux.org/title/Talk:GRUB/Tips_and_tricks))

Since [GRUB 2.12-1](https://gitlab.archlinux.org/archlinux/packaging/packages/grub/-/commit/beee9df4ae2e3b2150d4e54b3825064e77661cb4), in addition to the main configuration file `/etc/default/grub`, drop-in configuration snippets are, if any, read by `grub-mkconfig` from `/etc/default/grub.d/*.cfg`, and naturally, they have higher precedence than and override the main `/etc/default/grub` configuration file, are sourced lexicographically, and so on. This is an alternative to editing `/etc/default/grub` directly, and every mention of editing `/etc/default/grub` can be made to drop-ins located in this folder.

> **Note:**
> - The folder `/etc/default/grub.d` is not present after installing GRUB, and would have to be created manually first.
> - Do not confuse `/etc/default/grub.d` as being `/etc/grub.d`.

## Visual configuration

In GRUB it is possible, by default, to change the look of the menu. Make sure to initialize the GRUB graphical terminal, gfxterm, in `/etc/default/grub`:

```
GRUB_TERMINAL_OUTPUT="gfxterm"
```

### Setting the framebuffer resolution

GRUB can set the framebuffer for both GRUB itself (`GFXMODE`) and the kernel (`GFXPAYLOAD`). The old `vga=` way is deprecated. The preferred method is editing `/etc/default/grub` to set width (pixels) x height (pixels) x [color depth](https://en.wikipedia.org/wiki/color_depth):

```
GRUB_GFXMODE=1024x768x32
GRUB_GFXPAYLOAD_LINUX=keep
```

Multiple resolutions can be specified, including the default `auto`, so it is recommended that you edit the line to resemble `GRUB_GFXMODE=desired_resolution,fallback_such_as_1024x768,auto`. For more information, refer to [the GRUB gfxmode documentation](https://www.gnu.org/software/grub/manual/grub/html_node/gfxmode.html). The [gfxpayload](https://www.gnu.org/software/grub/manual/html_node/gfxpayload.html#gfxpayload) property will make sure the kernel keeps the resolution.

> **Note:**
> - Only the modes supported by the graphics card via [VESA BIOS Extensions](https://en.wikipedia.org/wiki/VESA_BIOS_Extensions) can be used. To view the list of supported modes, install [hwinfo](https://archlinux.org/packages/?name=hwinfo) and run `hwinfo --framebuffer` as root. Alternatively, enter the GRUB command line and run the command `videoinfo`.
> - Earlier versions of the [NVIDIA](../NVIDIA.md) proprietary driver (tested with GeForce GTX 970, driver: nvidia 370) accepts `GRUB_GFXMODE` in format `widthxheight-depth` (e.g. `1920x1200-24`, but not `1920x1200x24`). This does not appear to apply to newer cards and drivers. Pascal cards with more recent drivers (tested with GeForce GTX 1060 and nvidia 381.22) will not work with the suggested format and attempting to use it results in serious issues, including but not limited to system crashes and hard locks. The current driver and cards are best configured with `GRUB_GFXMODE` in the standard `widthxheightxdepth` format.
> - Make sure to run `grub-mkconfig -o /boot/grub/grub.cfg` after making changes.

If this method does not work for you, the deprecated `vga=` method will still work. Just add it next to the `"GRUB_CMDLINE_LINUX_DEFAULT="` line in `/etc/default/grub` for example: `"GRUB_CMDLINE_LINUX_DEFAULT="quiet splash vga=792"` will give you a `1024x768` resolution.

### Background image and bitmap fonts

GRUB comes with support for background images and bitmap fonts in `pf2` format. The [GNU Unifont](https://en.wikipedia.org/wiki/GNU_Unifont) font is included in the [grub](https://archlinux.org/packages/?name=grub) package under the filename `unicode.pf2`, or, as only ASCII characters under the name `ascii.pf2`. Run `pacman -Ql grub | grep pf2` to get the file paths.

Image formats supported include [JPEG](https://en.wikipedia.org/wiki/JPEG), [PNG](https://en.wikipedia.org/wiki/PNG) and [TGA](https://en.wikipedia.org/wiki/Truevision_TGA), providing the correct modules are loaded. The maximum supported resolution depends on your hardware.

Make sure you have set up the proper [framebuffer resolution](Tips_and_tricks.md#setting-the-framebuffer-resolution).

Edit `/etc/default/grub` like this:

```
GRUB_BACKGROUND="/boot/grub/myimage"
#GRUB_THEME="/path/to/gfxtheme"
GRUB_FONT="/path/to/font.pf2"
```

> **Note:** If you have installed GRUB on a separate partition, `/boot/grub/myimage` automatically becomes `/grub/myimage` in `grub.cfg`.

[Re-generate](configuration.md#generate-the-main-configuration-file) `grub.cfg` to apply the changes. If adding the splash image was successful, the user will see `"Found background image..."` in the terminal as the command is executed. If this phrase is not seen, the image information was probably not incorporated into the `grub.cfg` file.

If the image is not displayed, check:

- The path and the filename in `/etc/default/grub` are correct
- The image is of the proper size and format (tga, png, 8-bit jpg)
- The image was saved in the RGB mode, and is not indexed
- The console mode is not enabled in `/etc/default/grub`
- The command `grub-mkconfig` must be executed to place the background image information into the `/boot/grub/grub.cfg` file
- The `grub-mkconfig` scripts will not quote the file name in `grub.cfg` so make sure it does not contain spaces

### Theme

Here is an example for configuring Starfield theme which was included in GRUB package.

Edit `/etc/default/grub`:

```
GRUB_THEME="/usr/share/grub/themes/starfield/theme.txt"
```

[Re-generate](configuration.md#generate-the-main-configuration-file) `grub.cfg` to apply the changes. If configuring the theme was successful, you will see `Found theme: /usr/share/grub/themes/starfield/theme.txt` in the terminal.

Your splash image will usually not be displayed when using a theme.

> **Note:** GRUB can only load themes from paths accessible at boot. On encrypted drives, GRUB cannot access anything on the encrypted device before it is unlocked/mapped. See [\[2\]](https://bbs.archlinux.org/viewtopic.php?id=288619).
>
> If the theme path may be inaccessible (e.g. due to encryption or an unavailable partition), copy it to `/boot/grub/themes/` or install it using `grub-install --themes=theme_names ...`.

### Menu colors

You can set the menu colors in GRUB. The available colors for GRUB can be found in [the GRUB Manual](https://www.gnu.org/software/grub/manual/grub/html_node/color_005fnormal.html). Here is an example:

Edit `/etc/default/grub`:

```
GRUB_COLOR_NORMAL="light-blue/black"
GRUB_COLOR_HIGHLIGHT="light-cyan/blue"
```

### Hidden menu

One of the unique features of GRUB is hiding/skipping the menu and showing it by holding `Esc` when needed. You can also adjust whether you want to see the timeout counter.

Edit `/etc/default/grub` as you wish. Here are the lines you need to add to enable this feature, the timeout has been set to five seconds and to be shown to the user:

```
GRUB_TIMEOUT=5
GRUB_TIMEOUT_STYLE='countdown'
```

`GRUB_TIMEOUT` is how many seconds before displaying menu.

### Disable framebuffer

Users who use NVIDIA proprietary driver might wish to disable GRUB's framebuffer as it can cause problems with the binary driver.

To disable framebuffer, edit `/etc/default/grub` and uncomment the following line:

```
GRUB_TERMINAL_OUTPUT=console
```

Another option if you want to keep the framebuffer in GRUB is to revert to text mode just before starting the kernel. To do that modify the variable in `/etc/default/grub`:

```
GRUB_GFXPAYLOAD_LINUX=text
```

### Language

> **The factual accuracy of this article or section is disputed.** **Reason:** There is no need for a temporary solution when there is a permanent one in [Locale#LANGUAGE: fallback locales](../Locale.md#language-fallback-locales). (Discuss in [Talk:GRUB/Tips and tricks#Section 4.7: Language - Removal Template](https://wiki.archlinux.org/title/Talk:GRUB/Tips_and_tricks#Section_4.7:_Language_-_Removal_Template))

`grub-mkconfig` utilizes `gettext` for translations. The language used is determined by the [Locale#Variables](../Locale.md#variables).

> **Tip:** If a locale is placed after `en_US` or `en` in your `LANGUAGE` variable, `grub-mkconfig` might choose that secondary locale. This is because grub uses `C` as the default locale for English, but doesn't explicitly name or alias it as `en_US` or `en`. See [Locale#LANGUAGE: fallback locales](../Locale.md#language-fallback-locales) for permanent solution.

You can temporarily override the Locale when running `grub-mkconfig` to generate config in a specific language, for example English (C locale):

```
# LC_ALL=C grub-mkconfig -o /boot/grub/grub.cfg
```

## Booting ISO9660 image file directly via GRUB

GRUB supports booting from ISO images directly via loopback devices, see [Multiboot USB drive#Using GRUB and loopback devices](../Multiboot_USB_drive.md#using-grub-and-loopback-devices) for examples.

## Password protection of GRUB menu

> **Warning:** If someone has physical access to your machine and is able to boot a live USB/disk (*i.e.*, BIOS allows booting from an external disk), it is fairly trivial for one to modify GRUB configuration files to bypass this if `/boot` resides on an unencrypted partition. See [GRUB#Encrypted /boot](configuration.md#encrypted-boot) and [Security#Data-at-rest encryption](../Security/storage.md#data-at-rest-encryption).

If you want to secure GRUB so it is not possible for anyone to change boot parameters or use the command line, you can add a username and password to GRUB's configuration files. To do this, run the command `grub-mkpasswd-pbkdf2`, then enter a password and confirm it:

`$ grub-mkpasswd-pbkdf2`
```
[...]
PBKDF2 hash of your password is grub.pbkdf2.sha512.10000.C8ABD3E93C4DFC83138B0C7A3D719BC650E6234310DA069E6FDB0DD4156313DA3D0D9BFFC2846C21D5A2DDA515114CF6378F8A064C94198D0618E70D23717E82.509BFA8A4217EAD0B33C87432524C0B6B64B34FBAD22D3E6E6874D9B101996C5F98AB1746FE7C7199147ECF4ABD8661C222EEEDB7D14A843261FFF2C07B1269A
```

Then, adjust permissions on `/etc/grub.d/40_custom` such that only root can read it by running `chmod o-r /etc/grub.d/40_custom`. Then modify the file as following:

`/etc/grub.d/40_custom`
```
set superusers="username"
password_pbkdf2 username password-hash
```

where `password-hash` is the string starting with *grub.pbkdf2* generated by `grub-mkpasswd_pbkdf2`.

Regenerate your configuration file with `grub-mkconfig`. Accessing the GRUB command line, *boot parameters* and also **booting an entry** now require the specified username and password. The latter can be prevented by following [#Password protection of GRUB edit and console options only](Tips_and_tricks.md#password-protection-of-grub-edit-and-console-options-only).

This can be relaxed and further customized with configuring more users as described in the "Security" part of [the GRUB manual](https://www.gnu.org/software/grub/manual/grub.html#Security).

### Password protection of GRUB edit and console options only

Adding `--unrestricted` to a menu entry will allow any user to boot the OS while preventing the user from editing the entry and preventing access to the grub command console. Only a superuser or users specified with the `--user` switch will be able to edit the menu entry.

`/boot/grub/grub.cfg`
```
menuentry 'Arch Linux' --unrestricted --class arch --class gnu-linux --class os ...
```

> **The factual accuracy of this article or section is disputed.** **Reason:** `/etc/grub.d/10_linux` should not be edited, it will be overwritten when [grub](https://archlinux.org/packages/?name=grub) is updated. (Discuss in [Talk:GRUB/Tips and tricks](https://wiki.archlinux.org/title/Talk:GRUB/Tips_and_tricks))

In order to make Linux entries `--unrestricted`, the `CLASS` variable in the beginning of `/etc/grub.d/10_linux` can be modified.

`/etc/grub.d/10_linux`
```
CLASS="--class gnu-linux --class gnu --class os --unrestricted"
```

## Hide GRUB unless the Shift key is held down

In order to achieve the fastest possible boot, instead of having GRUB wait for a timeout, it is possible for GRUB to hide the menu unless the `Shift` key is held down or the `Esc` or `F4` key is pressed during GRUB's start-up.

In order to achieve this, you should add the following lines to `/etc/default/grub`:

```
GRUB_TIMEOUT=0
GRUB_TIMEOUT_STYLE=hidden
```

Then regenerate the grub configuration:

```
# grub-mkconfig -o /boot/grub/grub.cfg
```

## Combining the use of UUIDs and basic scripting

If you like the idea of using UUIDs to avoid unreliable BIOS mappings or are struggling with GRUB's syntax, here is an example boot menu item that uses UUIDs and a small script to direct GRUB to the proper disk partitions for your system. All you need to do is replace the UUIDs in the sample with the correct UUIDs for your system. The example applies to a system with a boot and root partition. You will obviously need to modify the GRUB configuration if you have additional partitions:

```
menuentry "Arch Linux 64" {
    # Set the UUIDs for your boot and root partition respectively
    set the_boot_uuid=ece0448f-bb08-486d-9864-ac3271bd8d07
    set the_root_uuid=c55da16f-e2af-4603-9e0b-03f5f565ec4a

    # (Note: This may be the same as your boot partition)

    # Get the boot/root devices and set them in the root and grub_boot variables
    search --fs-uuid $the_root_uuid --set=root
    search --fs-uuid $the_boot_uuid --set=grub_boot

    # Check to see if boot and root are equal.
    # If they are, then append /boot to $grub_boot (Since $grub_boot is actually the root partition)
    if [ $the_boot_uuid == $the_root_uuid ] ; then
        set grub_boot=($grub_boot)/boot
    else
        set grub_boot=($grub_boot)
    fi

    # $grub_boot now points to the correct location, so the following will properly find the kernel and initramfs
    linux $grub_boot/vmlinuz-linux root=/dev/disk/by-uuid/$the_root_uuid ro
    initrd $grub_boot/initramfs-linux.img
}
```

## Multiple entries

### Disable submenu

If you have multiple kernels installed, say linux and linux-lts, by default `grub-mkconfig` groups them in a submenu. If you do not like this behaviour you can go back to one single menu by adding the following line to `/etc/default/grub`:

```
GRUB_DISABLE_SUBMENU=y
```

### Recall previous entry

GRUB can remember the last entry you booted from and use this as the default entry to boot from next time. This is useful if you have multiple kernels (i.e., the current Arch one and the LTS kernel as a fallback option) or operating systems. To do this, edit `/etc/default/grub` and change the value of `GRUB_DEFAULT`:

```
GRUB_DEFAULT=saved
```

This ensures that GRUB will default to the saved entry. To enable saving the selected entry, add the following line to `/etc/default/grub`:

```
GRUB_SAVEDEFAULT=true
```

This will only work if /boot is not a btrfs, because grub cannot write to btrfs. But it will generate a misleading error message: "sparse file not allowed. Press any key to continue.".

> **Note:** Manually added menu items, e.g. Windows in `/etc/grub.d/40_custom` or `/boot/grub/custom.cfg`, will need `savedefault` added.

### Promote specific kernel image to the top-level

With the `GRUB_TOP_LEVEL` option a specific kernel image can be made the top-level entry if it is found in the scan by `grub-mkconfig`. This option should be an absolute path to a kernel image, e.g.

```
GRUB_TOP_LEVEL="/boot/vmlinuz-linux-lts"
```

which gives you a static preference for the lts kernel, in case you have also the standard kernel installed.

### Changing the default menu entry

To change the default selected entry, edit `/etc/default/grub` and change the value of `GRUB_DEFAULT`:

Using menu titles:

```
GRUB_DEFAULT='Advanced options for Arch Linux>Arch Linux, with Linux linux'
```

> **Note:** If you are using a non-English locale, the generated menu title may be different from the example above. It might be a good idea to add `LANG=C` above the `GRUB_DEFAULT` line, or set `GRUB_DEFAULT` according to the correct title in your locale.

Using numbers:

```
GRUB_DEFAULT="1>2"
```

Grub identifies entries in the [generated menu](configuration.md#generated-grubcfg) (i.e. `/boot/grub/grub.cfg`) counted from zero. That means `0` for the first entry which is the default value, `1` for the second and so on. Main and submenu entries are separated by a `>` and are both identified by a number, title, or ID.

The example above boots the third entry from the main menu 'Advanced options for Arch Linux'.

Using IDs (see value after --id or $menuentry_id_option in grub.cfg if generating your grub.cfg):

```
GRUB_DEFAULT="gnulinux-advanced-39c666d6-c7fc-4fa6-8287-9540056f5a02>gnulinux-linux-zen-advanced-39c666d6-c7fc-4fa6-8287-9540056f5a02"
```

Documentation of all three identifier methods: <https://www.gnu.org/software/grub/manual/grub/html_node/default.html>

### Boot non-default entry only once

> **The factual accuracy of this article or section is disputed.** **Reason:** Are only some Debian derivatives do not seem to require the settings in the Note any more (Discuss in [Talk:GRUB/Tips and tricks#Is now days, grub-reboot does not take care for everything?](https://wiki.archlinux.org/title/Talk:GRUB/Tips_and_tricks#Is_now_days,_grub-reboot_does_not_take_care_for_everything?))

The command `grub-reboot` is very helpful to boot another entry than the default only once. GRUB loads the entry passed in the first command line argument, when the system is rebooted the next time. Most importantly GRUB returns to loading the default entry for all future booting. Changing the configuration file or selecting an entry in the GRUB menu is not necessary.

> **Note:** This requires `GRUB_DEFAULT=saved` in `/etc/default/grub` (and then regenerating `grub.cfg`) or, in case of hand-made `grub.cfg`, the line `set default="${saved_entry}"`.

## Play a tune

You can play a tune through the PC-speaker while booting (right before the menu appears) by modifying the variable `GRUB_INIT_TUNE`:

```
GRUB_INIT_TUNE="tempo [note_pitch note_duration] [second_note_pitch second_note_duration] ..."
```

> **Note:** The boot menu **will not be displayed** until the music is finished playing.

You can add [a menu entry](https://gist.github.com/erus/d7f9f6f43744f94f0bd5b8487e057269) to play each of these common `GRUB_INIT_TUNE` samples by creating the linked `/etc/grub.d/91_tune_demo` and then re-running `grub-mkconfig`.

For information on this, you can look at `info grub -n play`, while some [collections](https://gist.github.com/ArtBIT/cfb030c0791b42330381acce33f82ca0) exist.

## Manual configuration of core image for early boot

If you require a special keymap or other complex steps that GRUB is not able to configure automatically in order to make `/boot` available to the GRUB environment, you can generate a core image yourself. On UEFI systems, the core image is the `grubx64.efi` file that is loaded by the firmware on boot. Building your own core image will allow you to embed any modules required for very early boot, as well as a configuration script to bootstrap GRUB.

Firstly, taking as an example a requirement for the `dvorak` keymap embedded in early-boot in order to enter a password for an encrypted `/boot` on a UEFI system:

Determine from the generated `/boot/grub/grub.cfg` file what modules are required in order to mount the crypted `/boot`. For instance, under your `menuentry` you should see lines similar to:

```
insmod diskfilter cryptodisk luks gcry_rijndael gcry_rijndael gcry_sha256
insmod ext2
cryptomount -u 1234abcdef1234abcdef1234abcdef
set root='cryptouuid/1234abcdef1234abcdef1234abcdef'
```

Take note of all of those modules: they will need to be included in the core image. Now, create a tarball containing your keymap. This will be bundled in the core image as a memdisk:

```
# grub-kbdcomp -o dvorak.gkb dvorak
# tar cf memdisk.tar dvorak.gkb
```

Now create a configuration file to be used in the GRUB core image. This is in the same format as your regular grub config, but need contain only a few lines to find and load the main configuration file on the `/boot` partition:

`early-grub.cfg`
```
set root=(memdisk)
set prefix=($root)/

terminal_input at_keyboard
keymap /dvorak.gkb

cryptomount -u 1234abcdef1234abcdef1234abcdef
set root='cryptouuid/1234abcdef1234abcdef1234abcdef'
set prefix=($root)/grub

configfile grub.cfg
```

Finally, generate the core image, listing all of the modules determined to be required in the generated `grub.cfg`, along with any modules used in the `early-grub.cfg` script. The example above needs `memdisk`, `tar`, `at_keyboard`, `keylayouts` and `configfile`.

```
# grub-mkimage -c early-grub.cfg -o grubx64.efi -O x86_64-efi -m memdisk.tar diskfilter cryptodisk luks gcry_rijndael gcry_sha256 ext2 memdisk tar at_keyboard keylayouts configfile
```

The generated EFI core image can now be used in the same way as the image that is generated automatically by `grub-install`: place it in your [EFI system partition](../EFI_system_partition.md) and enable it with `efibootmgr`, or configure as appropriate for your system firmware.

See also [Debian cryptsetup docs](https://cryptsetup-team.pages.debian.net/cryptsetup/encrypted-boot.html#using-a-custom-keyboard-layout).

## UEFI further reading

Below is other relevant information regarding installing Arch via UEFI.

### Alternative install method

> **This article or section needs expansion.** **Reason:** What would be the reason to place all of GRUB's files in the ESP? (Discuss in [Talk:GRUB/Tips and tricks#UEFI further reading/Alternative install method](https://wiki.archlinux.org/title/Talk:GRUB/Tips_and_tricks#UEFI_further_reading/Alternative_install_method))

Usually, GRUB keeps all files, including configuration files, in `/boot`, regardless of where the EFI system partition is mounted.

If you want to keep these files inside the EFI system partition itself, add `--boot-directory=esp` to the grub-install command:

```
# grub-install --target=x86_64-efi --efi-directory=esp --bootloader-id=grub --boot-directory=esp --debug
```

This puts all GRUB files in `esp/grub`, instead of in `/boot/grub`. When using this method, make sure you have *grub-mkconfig* put the configuration file in the same place:

```
# grub-mkconfig -o esp/grub/grub.cfg
```

Configuration is otherwise the same.

### UEFI firmware workaround

See [GRUB#Default/fallback boot path](troubleshooting.md#defaultfallback-boot-path).

### GRUB standalone

This section assumes you are creating a standalone GRUB for x86_64 systems (x86_64-efi). For 32-bit (IA32) EFI systems, replace `x86_64-efi` with `i386-efi` where appropriate.

It is possible to create a `grubx64_standalone.efi` application which has all the modules embedded in a tar archive within the UEFI application, thus removing the need to have a separate directory populated with all of the GRUB UEFI modules and other related files. This is done using the `grub-mkstandalone` command (included in [grub](https://archlinux.org/packages/?name=grub)) as follows:

```
# echo 'configfile ${cmdpath}/grub.cfg' > /tmp/grub.cfg
# grub-mkstandalone -d /usr/lib/grub/x86_64-efi/ -O x86_64-efi --modules="part_gpt part_msdos" --locales="en@quot" --themes="" -o "esp/EFI/grub/grubx64_standalone.efi" "/boot/grub/grub.cfg=/tmp/grub.cfg" -v
```

Then copy the GRUB configuration file to `esp/EFI/grub/grub.cfg` and create a UEFI Boot Manager entry for `esp/EFI/grub/grubx64_standalone.efi` using [efibootmgr](../Unified_Extensible_Firmware_Interface.md#efibootmgr).

> **Note:** The option `--modules="part_gpt part_msdos"` (with the quotes) is necessary for the `${cmdpath}` feature to work properly.

> **Warning:**
> - You may find that the `grub.cfg` file is not loaded due to `${cmdpath}` missing a slash (i.e. `(hd1,msdos2)EFI/Boot` instead of `(hd1,msdos2)/EFI/Boot`) and so you are dropped into a GRUB shell. If this happens determine what `${cmdpath}` is set to (`echo ${cmdpath}` ) and then load the configuration file manually (e.g. `configfile (hd1,msdos2)/EFI/Boot/grub.cfg`).
> - If Secure Boot with shim is used, remember to add the SBAT section using `--sbat /usr/share/grub/sbat.csv`.

#### Technical information

The GRUB EFI file always expects its configuration file to be at `${prefix}/grub.cfg`. However in the standalone GRUB EFI file, the `${prefix}` is located inside a tar archive and embedded inside the standalone GRUB EFI file itself (inside the GRUB environment, it is denoted by `"(memdisk)"`, without quotes). This tar archive contains all the files that would be stored normally at `/boot/grub` in case of a normal GRUB EFI install.

Due to this embedding of `/boot/grub` contents inside the standalone image itself, it does not rely on actual (external) `/boot/grub` for anything. Thus in case of standalone GRUB EFI file `${prefix}==(memdisk)/boot/grub` and the standalone GRUB EFI file reads expects the configuration file to be at `${prefix}/grub.cfg==(memdisk)/boot/grub/grub.cfg`.

Hence to make sure the standalone GRUB EFI file reads the external `grub.cfg` located in the same directory as the EFI file (inside the GRUB environment, it is denoted by `${cmdpath}` ), we create a simple `/tmp/grub.cfg` which instructs GRUB to use `${cmdpath}/grub.cfg` as its configuration (`configfile ${cmdpath}/grub.cfg` command in `(memdisk)/boot/grub/grub.cfg`). We then instruct grub-mkstandalone to copy this `/tmp/grub.cfg` file to `${prefix}/grub.cfg` (which is actually `(memdisk)/boot/grub/grub.cfg`) using the option `"boot/grub/grub.cfg=/tmp/grub.cfg"`.

This way, the standalone GRUB EFI file and actual `grub.cfg` can be stored in any directory inside the EFI system partition (as long as they are in the same directory), thus making them portable.

### UEFI and BIOS installation

> **This article or section needs expansion.** **Reason:** Is this the same as [Multiboot USB drive#Hybrid UEFI GPT + BIOS GPT/MBR boot](../Multiboot_USB_drive.md#hybrid-uefi-gpt--bios-gptmbr-boot)? Does it work without hybrid MBR? (Discuss in [Talk:GRUB/Tips and tricks#Section 12.4: UEFI and BIOS installation](https://wiki.archlinux.org/title/Talk:GRUB/Tips_and_tricks#Section_12.4:_UEFI_and_BIOS_installation))

If your arch installation should be bootable on both UEFI and BIOS systems, install [GRUB](../GRUB.md) using both methods. Partition the disk as GPT, create an [EFI system partition](../EFI_system_partition.md) and a BIOS boot partition as well, mount the ESP at `/efi` and run the GRUB install commands for both ways.

```
# grub-install --target=i386-pc --recheck /dev/sdx
# grub-install --target=x86_64-efi --efi-directory=/efi --bootloader-id=GRUB --recheck
```

In a BIOS system the EFI variables are not present, thus the UEFI NVRAM boot entries cannot be set and the 2nd command will report an error. By using the `--no-nvram` and `--removable` option the system will have a good chance to be bootable in UEFI mode too:

```
# grub-install --target=i386-pc --recheck /dev/sdx
# grub-install --target=x86_64-efi --efi-directory=/efi --recheck --removable --no-nvram
```

For some BIOS implementations it may be necessary to set the PMBR’s boot flag, e.g. with parted

```
(parted) disk_set pmbr_boot on
```

## Speeding up LUKS decryption in GRUB

> **Warning:** Before following this section, make sure you understand the importance of high entropy passwords. Information on how to generate secure passwords can be found at [Wikipedia:Password strength](https://en.wikipedia.org/wiki/Password_strength). Also make sure you do understand the basics of cryptography in use. Using parameters unsuitable for the given feature may render your system unusable.

Upon boot [GRUB](../GRUB.md) may in some cases take a long time to verify the password. This can be due to a high cost parameters of the [key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function), which you can check as follows:

```
# cryptsetup luksDump /dev/sda3
```

The problem is that the cost parameters for a given keyslot are generated when the key is added to ensure a balance between being high enough to protect against brute force attacks and low enough to allow for fast key derivation by estimating the capabilities of your computer. However, when [GRUB](../GRUB.md) is started, it might not have the same computational resources at hand, thus being vastly slower.

If your password provides enough entropy to counter common attacks by itself, you can lower the parameters. For example to lower the iteration count of [PBKDF2](https://en.wikipedia.org/wiki/PBKDF2), use:

```
# cryptsetup luksChangeKey --pbkdf-force-iterations 1000 /dev/sda3
```

A minimum of 1000 iterations is recommended as per [RFC 2898](https://tools.ietf.org/html/rfc2898), but you should aim for higher values if you can (The cost for an attacker as well as the time for key derivation scale linearly).

Recommended parameters for [Argon2](https://en.wikipedia.org/wiki/Argon2) are discussed in [RFC 9106](https://tools.ietf.org/html/rfc9106).

> **Tip:** [GRUB](../GRUB.md) tries enabled key slots sequentially. When adding keys, the `--key-slot` option can be used to specify a key slot explicitly.

## Decrypt LUKS protected disk with the TPM

In recent version of GRUB (since `2.14-rc1`), it is possible to use the TPM to unlock an encrypted disk. It is useful if `/boot` partition is encrypted as it avoids the need to enter the passphrase at boot and makes unattended boot possible.

The first step consists in creating a random LUKS key and adding it to the store. This is achieved as follows (ajust the `0228eb43-a7cc-4737-a0d3-cf784154feea` UUID to match the encrypted disk on your system):

```
# dd if=/dev/urandom of=luks-key bs=1 count=32
# cryptsetup luksAddKey /dev/disk/by-uuid/0228eb43-a7cc-4737-a0d3-cf784154feea luks-key --pbkdf=pbkdf2 --hash=sha512
```

The key can be sealed with the TPM and stored on the unencrypted *esp* partition as follows:

```
# grub-protect --action=add --protector=tpm2 --tpm2-pcrs=7 --tpm2key --tpm2-keyfile=luks-key --tpm2-outfile=esp/EFI/GRUB/sealed.tpm
```

Note that the tpm2-pcrs parameter can be adjusted to your needs. See [Trusted_Platform_Module#Accessing_PCR_registers](../Trusted_Platform_Module.md#accessing-pcr-registers) for more information.

Create a early grub boot script in `/boot/grub/early-grub.cfg` with the following content:

```
clear
echo 'Starting grub...'
tpm2_key_protector_init --tpm2key=(hd0,gpt1)/efi/grub/sealed.tpm
cryptomount -u 0228eb43-a7cc-4737-a0d3-cf784154feea -P tpm2
set root='cryptouuid/0228eb43-a7cc-4737-a0d3-cf784154feea'
set prefix=($root)/@/boot/grub
configfile grub.cfg
```

In the above script, you need to adjust the UUID of the disk and the prefix to the `/boot/grub` directory. In this example, the `/boot/grub` directory is located in the `@` subvolume of a [Btrfs](../Btrfs.md) filesystem.

Regenerate the GRUB efi binary and make sure to include all the modules you need.

```
# grub-mkimage -p /boot/grub --disable-shim-lock -c /boot/grub/early-grub.cfg -o esp/EFI/GRUB/grubx64.efi -O x86_64-efi part_gpt cryptodisk luks2 gcry_rijndael gcry_sha256 gcry_sha512 btrfs tpm2_key_protector fat configfile tpm echo
```

If secure boot is enabled, don't forget to sign the grub efi binary. For instance with `sbctl`:

```
# sbctl sign esp/EFI/GRUB/grubx64.efi
```

See [Unified_Extensible_Firmware_Interface/Secure_Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) for more information.

## See also

- [GRUB 2 theme tutorial](http://wiki.rosalab.ru/en/index.php/Grub2_theme_tutorial) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-17—HTTP 404\]
