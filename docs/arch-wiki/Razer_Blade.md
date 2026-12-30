---
title: "Razer Blade"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Razer_Blade"
license: "GFDL-1.3-or-later"
categories: ["Razer"]
revision: 887466
updated: "2026-10-10"
---

# Razer Blade

Razer Blade is Razer's line of gaming laptops. As of 2018, the lineup consists of a 13" model (Razer Blade Stealth), 15" model (Razer Blade), and a 17" model (Razer Blade Pro). It is known to have very limited bios feature and limited Linux stability.

> **This article or section needs expansion.** **Reason:** Which specific model does this apply to? Is the following still applicable? (Discuss in [Talk:Razer Blade](https://wiki.archlinux.org/title/Talk:Razer_Blade))

Due to the proprietary SBUI trackpad on the 17" model, it will be extremely difficult to get it to work without extensive USB protocol reversing.

## Installation

Before uninstalling Windows, make sure to update the bios. It is easier to install the Razer drivers with Windows. You can find updates on the [support page](https://support.razer.com/gaming-laptops/filter/family/0/type/laptops) related to your model.

If you are for some reason unable to boot into Windows to perform the update, there is still a [patch](https://github.com/jbdrthapa/razerblade15/blob/master/razerfiles/touchpad/translation_fix/pinctrl-intel-translation-fix.patch) that you can apply to your kernel build to get things working. However, this will unlikely be maintained due to the availability of the BIOS patch.

The normal installation process works in general with the exceptions enumerated below.

### Touchpad

[Install](Help/Reading.md#installation-of-packages) the [xf86-input-libinput](https://archlinux.org/packages/?name=xf86-input-libinput) package: this is also the only one that will enable natural scrolling. See [libinput](Libinput.md) for more information on this driver.

Alternatively, if you prefer using the [Touchpad Synaptics](Touchpad_Synaptics.md) driver, [install](Help/Reading.md#installation-of-packages) the [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) package.

If you have issues with the touchpad not working after resuming from sleep, restarting the module i2c_hid seems to work.

In the 2013 version, the touchpad works only on Linux 4.0+ **without** libinput-based X.Org input driver (xf86-input-libinput) thanks to [Andrew Duggan's work](https://git.kernel.org/cgit/linux/kernel/git/jikos/hid.git/log/drivers/hid/hid-rmi.c?h=for-3.20/rmi).

In the 2018 version, the touchpad works with the vanilla kernel with [BIOS version 1.05](https://dl.razer.com/drivers/BladeC1/Razer%20Blade%2015%20%282018%29%20BIOS%20update%20v1.05.pdf).

In the 2019 version, the touchpad works with the vanilla kernel and BIOS version 1.02.

### Touchscreen

While the touchscreen will provide basic functionality out of the box, it is best to use [touchegg](https://archlinux.org/packages/?name=touchegg) to configure multitouch gestures. These include two-finger scrolling, right-click, etc.

### Graphics drivers

The graphics card works OK with the standard Intel drivers which you can [install](Help/Reading.md#installation-of-packages) with the [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) package. See [Intel graphics](Intel_graphics.md) for more information on installation and configuration.

Issues with screen flickering seem to be resolved by changing *AccelMethod* to *uxa* as described in the [SNA issues](Intel_graphics.md#accelmethod) section.

```
# cat >/etc/X11/xorg.conf.d/20-intel.conf
Section "Device"
  Identifier  "Intel Graphics"
  Driver      "intel"
  Option      "AccelMethod"  "uxa"
  #Option      "AccelMethod"  "sna"
EndSection
```

If you experience screen tearing while scrolling, add the following line to the configuration above: `Option "TearFree" "true"` and set the "AccelMethod" to "sna" and comment out "uxa".

If you have an Intel Kaby Lake chip [Wikipedia:Kaby Lake](https://en.wikipedia.org/wiki/Kaby_Lake), and the issue is not fixed with the configuration above, add to `i915.enable_rc6=0` to the [kernel parameters](Kernel_parameters.md).

### Hybrid graphics

If the discrete [NVIDIA](NVIDIA.md) GPU is switched off before starting Xorg or Wayland, then the system freezes. The only possible solution is to manually disable/enable the discrete card after starting the graphical session. However, there is an ACPI DSDT fix available which fixes this problem. Check the [repository](https://github.com/m4ng0squ4sh/razer_blade_14_2016_acpi_dsdt) and [DSDT](DSDT.md) for more information.

If you experience very poor battery life compared to Windows, even after implementing Powertop, TPL and cpupower-gui recommendations, try reverting back to the nvidia525 drivers instead of the nvidia535 drivers; the 535xx series have a known bug which does not properly power down the dGPU even when the iGPU is set to integrated.

### Keyboard backlight

There are two drivers to control the keyboard backlight:

- **OpenRazer** — Allows changing the effects and colours for a multitude of Razer peripherals. This one is recommended for a desktop setup with Razer peripherals. It comes with a python library and various GUIs are available to configure it. On a laptop the BIOS still handles to turning on and off of the keyboard backlight without possibility of changing what triggers it or how long for (touchpad activity won't turn the keyboard backlight on for example).
  <https://openrazer.github.io/> || [openrazer-driver-dkms](https://archlinux.org/packages/?name=openrazer-driver-dkms)

- **Razer Laptop Control** — Is the laptop centric driver. It allows changing the colours and effects as well as fan speed and power mode. It comes with a command line interface and takes precedence over the BIOS which allows complete control over the backlight, via Bash scripts for example.
  <https://github.com/Razer-Linux/razer-laptop-control-no-dkms/> || [razer-laptop-control-git](https://aur.archlinux.org/packages/razer-laptop-control-git/) (AUR)

## Known issues

### Thunderbolt

While thunderbolt does work (tested thunderbolt 4 on 2021 Razer Blade Stealth 13"), there are many issues that could arise due to the limited capabilities of the bios. For example, the latest kernels will segfault for some thunderbolt drivers (such as those for [blackmagic video capture device](https://www.blackmagicdesign.com/au/support/download/d8d865ebb94b49a79d879173f8bdf368/Linux)), and solutions that work on thinkpad, such a turning of Intel VT or other bios features, are not available on the Razer series of laptops.

### Audio

#### No Sound

On newer models (such as RZ09-0409x from 2021), [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) is required for the built-in Intel sound card and the headphone jack (aux port) to work.

If the speakers are detected but don't produce any sound try the script [verbs](https://github.com/jbdrthapa/razerblade14) until there is a proper kernel fix available.

#### Bad Sound from headphone jack

On newer models (such as Blade 14+ 2021), the quality from the headphone jack is very bad/low volume, and is unusable. You can use Bluetooth, the internal speakers, or a USB audio adapter to remedy this.

#### Bad sound from speakers

Razer models can require equalization to sound as good as they do in their windows configurations. [EasyEffects](PipeWire.md#easyeffects), Calf, or Carla can be used with parametric equalizers to fix that issue. Equalization can be automatically applied using PipeWire filters, which may be more user friendly than running one of these tools constantly.

In the following example, Freq, Q, and Gain settings are copied directly from saved LSP Parametric Equalizer configuration - equalized on a 2022 Blade 15" Advanced RZ09-421. The mix node dumps 5% of input to account for increases in the mid-range. It uses wireplumber smart filter features to auto-wire the filter to the correct interface, without touching the default audio sink. This pipewire config could be placed under `~/.config/pipewire/pipewire.conf.d/razer.conf`.

```
context.modules = [
    { name = libpipewire-module-filter-chain
        args = {
            node.description = "Equalizer Sink"
            media.name       = "Equalizer Sink"
            filter.graph = {
                nodes = [
                    {
                        type    = builtin
                        name    = eq_band_0
                        label   = bq_lowpass
                        control = { "Freq" = 18000.0 "Q" = 0.707 "Gain" = 0.0 }
                    }
                    {
                        type    = builtin
                        name    = eq_band_1
                        label   = bq_peaking
                        control = { "Freq" = 250.0 "Q" = 1.0 "Gain" = 4.3 }
                    }
                    {
                        type    = builtin
                        name    = eq_band_2
                        label   = bq_peaking
                        control = { "Freq" = 500.0 "Q" = 1.698 "Gain" = -4.3 }
                    }
                    {
                        type    = builtin
                        name    = eq_band_3
                        label   = bq_peaking
                        control = { "Freq" = 760.612 "Q" = 1.0 "Gain" = -8.7 }
                    }
                    {
                        type    = builtin
                        name    = eq_band_4
                        label   = bq_peaking
                        control = { "Freq" = 8000.0 "Q" = 1.0 "Gain" = -1.2 }
                    }
                    {
                        type    = builtin
                        name    = eq_band_5
                        label   = bq_highshelf
                        control = { "Freq" = 5000.0 "Q" = 0.707 "Gain" = 0.0 }
                    }
                    {
                        name   = mix
                        type   = builtin
                        label  = mixer
                        control = {
                          "Gain 1" = .95
                        }
                    }
                ]
                links = [
                    { output = "mix:Out" input = "eq_band_0:In" }
                    { output = "eq_band_0:Out" input = "eq_band_1:In" }
                    { output = "eq_band_1:Out" input = "eq_band_2:In" }
                    { output = "eq_band_2:Out" input = "eq_band_3:In" }
                    { output = "eq_band_3:Out" input = "eq_band_4:In" }
                    { output = "eq_band_4:Out" input = "eq_band_5:In" }
                ]
                inputs  = [ "mix:In 1" ]
                outputs = [  "eq_band_5:Out"  ]
            }
	    audio.channels = 2
	    audio.position = [ FL FR ]
        capture.props = {
            node.name   = "effect_input.eq6"
            media.class = Audio/Sink
            filter.smart = true
            filter.smart.name = "effect_input.eq6.smart.1"
            filter.smart.target = { node.name = "alsa_output.pci-0000_00_1f.3-platform-skl_hda_dsp_generic.HiFi__Speaker__sink" }
        }
        playback.props = {
            node.name   = "effect_output.eq6"
            node.passive = true
        }

        }
    }
]
```

Get the `node.name` for the `smart.target` parameter by inspecting the default sink `wpctl status` :

```
#wpctl inspect 75 | grep 'node\.name'
  * node.name = "alsa_output.pci-0000_00_1f.3-platform-skl_hda_dsp_generic.HiFi__Speaker__sink"
```

The id for the default output can be found `wpctl status | grep '\*' | head -n1` or by examining `wpctl status`.

Apply the settings by restarting pipewire and wireplumber services `systemctl --user restart pipewire && systemctl --user restart wireplumber`

### Left/Right Speaker Signal is Reversed

On the RZ09-421 model left/right speaker sound is swapped.

This can be automatically corrected using a pipewire configuration that follows. The example uses wireplumber smart filter features to auto-wire the filter to the correct interface, without touching the default audio sink. File `~/.config/pipewire/pipewire.conf.d/razer_speaker_swap.conf`:

```
context.modules = [
    { name = libpipewire-module-filter-chain
        args = {
            node.description = "remap-FL-FR-to-FR-FL"
            media.name       = "remap-FL-FR-to-FR-FL"
            filter.graph = {
                nodes = [
                    {
                        name   = copyIL
                        type   = builtin
                        label  = copy
                    }
                    {
                        name   = copyIR
                        type   = builtin
                        label  = copy
                    }
                    {
                        name   = copyOL
                        type   = builtin
                        label  = copy
                    }
                    {
                        name   = copyOR
                        type   = builtin
                        label  = copy
                    }
                ]
                links = [
                # we can only tee from nodes, not inputs so we need
                # to copy the inputs and then tee.
                    { output = "copyIL:Out" input = "copyOR:In" }
                    { output = "copyIR:Out" input = "copyOL:In" }
                ]
                inputs  = [ "copyIL:In"  "copyIR:In" ]
                outputs = [ "copyOL:Out" "copyOR:Out" ]
            }
            capture.props = {
                node.name         = "remap_input.remap-FL-FR-to-FR-FL"
                audio.position    = [ FL FR ]
                stream.dont-remix = true
                node.passive      = true
                media.class = Audio/Sink
                filter.smart = true
                filter.smart.name = "swapflfr"
                filter.smart.target = { node.name = "alsa_output.pci-0000_00_1f.3-platform-skl_hda_dsp_generic.HiFi__Speaker__sink" }
            }
            playback.props = {
                node.name         = "remap_output.remap-FL-FR-to-FR-FL"
                audio.position    = [ FL FR ]
            }
        }
    }
]
```

Get the `node.name` for the `smart.target` parameter by inspecting the default sink `wpctl status` :

```
#wpctl inspect 75 | grep 'node\.name'
  * node.name = "alsa_output.pci-0000_00_1f.3-platform-skl_hda_dsp_generic.HiFi__Speaker__sink"
```

The id for the default output can be found `wpctl status | grep '\*' | head -n1` or by examining `wpctl status`. This effect can be chained with the equalized described in the previous section by adding a wireplumber filter smart rule to `capture.props` : `filter.smart.after = [ "effect_input.eq6.smart.1"]`

Apply the settings by restarting pipewire and wireplumber services `systemctl --user restart pipewire && systemctl --user restart wireplumber`

### Dual Boot

On later 'Kaby Lake' Intel CPU, if you also have a dual-boot with Windows, you might experience some audio issues when booting to Windows and restarting on Linux. The problem is no sound from the speakers and some cracking noises on the headphones—especially when using the touchpad. No official solution has been posted yet, but a quick hack is to completely shut down the computer (so power off, not restart).

### Secure Boot

The bios does not allow changing signing keys. Therefore, it is not possible to setup a full secure boot system on most Razer hardware. Tested on 2021 Razer Blade Stealth 13" but based on forum posts and research, it appears to apply to many other Razer laptops. We tested appending or changing keys using efitools KeyTool.efi or the efi-updatevars tool; neither work.

### Suspend issues

- If the fan is running when executing `systemctl suspend`, the fan will stay running constantly (tested on Razer Blade Stealth 13" 2021).
- [Changing the suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method) to `deep` on newer laptops may resolve this issue (tested on Razer Blade 15 2023).

### Touchpad issues

- Touchpad activates when typing. Despite settings in the window manager to ignore touchpad when typing, this still happens often. No easy resolution is available, and one probably needs to disable the right half of the touch pad as nearly every Razer laptop positions the touchpad off-center from the space bar, causing unwanted touches very often from the right side
- The location of the right click is uncomfortable on nearly every Razer laptop. There is no known way with libinput or synaptics drivers to change the x,z division of the mousepad so that it better aligns with hand placement. Currently, one must take their right hand entirely off the keyboard to get to the right mouse button. A workaround can be to turn on left-handed mode (if you are right handed) so that the secondary click is the far left instead of far right.

### Webcam power drain

- The webcam is constantly consuming power regardless of whether it is in use or not as seen in `powertop`. The recommended methods for disabling the webcam work to disable the webcam but power drain remains constant. Those methods include added `blacklist uvcvideo` to `/etc/modprobe.d/blocklist.conf` and `echo usb-id > /sys/bus/usb/drivers/unbind`. We observed that the only way to get the power drain to reduce is to first fully load uvcvideo module after system has completely started and then after that unload and unbind.

### SwitchBlade UI not working (2013)

[Source](http://forum.notebookreview.com/razer/729380-razer-blade-pro-under-linux.html)

- SwitchBlade UI, the secondary LCD placed next to keyboard found in some models, does not work due to lack of drivers.

## Tips and tricks

### Tweaking

If you are using [GNOME](GNOME.md), the *gnome-tweak-tool* can be used to adjust the window and font scaling. A font scale of *1.25* puts the font sizes closer to how they are displayed by default in Windows 10.

If you are using an external monitor that is not [HiDPI](HiDPI.md), you can use *xrandr* to alter the scaling of the external monitor using the instructions for [multiple displays](HiDPI.md#multiple-displays). You may have better results though running [GNOME](GNOME.md) on [Wayland](Wayland.md). When installed, clicking the gear icon in [GDM](GDM.md) will allow you to select *Gnome On Wayland* and will default to that in the future.

### Power management

[Configuration option 1](https://github.com/Askannz/optimus-manager/wiki/A-guide--to-power-management-options) is compatible if you use [optimus manager](NVIDIA_Optimus.md#using-optimus-manager) to switch between Intel and NVIDIA drivers.

#### Power modes and fan control

[Razer-Laptop-Control](https://github.com/rnd-ash/razer-laptop-control) can be used to switch between balanced, gaming and creator power modes, as well as manually adjust fan RPM for much better gaming performance and cooling. You can install it via [razer-laptop-control-dkms-git](https://aur.archlinux.org/packages/razer-laptop-control-dkms-git/) (AUR) package for the driver and use the [razer-laptop-control-git](https://aur.archlinux.org/packages/razer-laptop-control-git/) (AUR) package for the CLI tool.

Note: The original project has been publicly archived, consider using this updated fork instead [Razer-Control-Revived](https://github.com/encomjp/razer-control-revived) made by Adrian Kozlowski [\[1\]](https://adrian-kozlowski.de/en/project), it offers a a cli tool and neat GUI interface, somewhat similar to the razer windows desktop application. As of this writing, it's the most recently updated and active project.

[Razer-ctl](https://github.com/blauzim/razer-ctl/) is another fork of the original project, it offers a cli tool and a minimal tray application in contrast to the GUI aproach of the Razer-Control-Revived fork, which some users might prefer.

## Troubleshooting

First power reset the notebook:

1. Shut down the notebook.
2. Disconnect the power cable and all other connected devices.
3. Press and hold the power key for 60 seconds.
4. Plug in the power cable.
5. Restart the notebook.

### 2016 model issues

#### Webcam

There is a known issue using high resolutions (more than 360p) on the webcam video driver used by this models. This is well described in this issue [#207045](https://bugzilla.kernel.org/show_bug.cgi?id=207045#c3) from the Linux [Kernel](Kernel.md). You can solve it using [Arch build system](https://wiki.archlinux.org/title/Arch_build_system) to build your custom kernel and applying this small [patch](https://lore.kernel.org/patchwork/patch/1227775/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-10-12—HTTP 404\].

Here is how to [Patch](https://wiki.archlinux.org/title/Patching_packages) your kernel.

### 2014 model issues

[Source](http://forum.notebookreview.com/razer/751074-2014-razer-blade-14-linux.html)

- touchpad (multitouch, although this may be a kernel bug that has since been fixed)
- keys to increase/decrease screen illumination not working
- keys to increase/decrease keyboard illumination not working

#### Possible trackpad solution

[Source](https://web.archive.org/web/20140912193000/https://bbs.archlinux.org/viewtopic.php?id=173356&p=2)

```
$ git clone https://github.com/aduggan/hid-rmi.git -b rb14 # and then install it
# depmod -a
```

Then [install](Help/Reading.md#installation-of-packages) the [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) package.

Feature still not working: pinch to zoom, 3rd mouse button.

### Webcam

Setting the uvcvideo option "quirks=128" appears to let the webcam work at 720p30, thus enabling [Google Hangouts](https://hangouts.google.com) support. [cheese](https://aur.archlinux.org/packages/cheese/) (AUR) works after changing resolution to 720p and relaunching. Multiplying the quirk by a power of 2+ further improves video quality to a point. "quirks=512" seems to work best for one user.

`/etc/modprobe.d/uvcvideo.conf`
```
## fix issue with built-in webcam
options uvcvideo quirks=512
```

### Keyboard

The [openrazer-meta-git](https://aur.archlinux.org/packages/openrazer-meta-git/) (AUR) package enables backlight control capabilities (including effects) and macro controls. You may use [polychromatic](https://aur.archlinux.org/packages/polychromatic/) (AUR) or [razercommander-git](https://aur.archlinux.org/packages/razercommander-git/) (AUR) for a GUI to set the keyboard options.

For more information on OpenRazer, see [Razer peripherals#OpenRazer](Razer_peripherals.md#openrazer).

### Infinite suspend loop

Add the following [kernel parameter](Kernel_parameters.md):

```
button.lid_init_state=open
```

to fix the suspend-resume-loop after closing the lid the first time after boot.

### Suspend loop

Suspending (Close laptop lid) does not seem to work with a basic installation. The lid state transitions from "open" to "closed" correctly the first time (and the system suspends), but after resuming from suspend by opening the lid, the lid state does not change back to "open". This results in the laptop entering a suspend loop because systemd monitors the lid state, sees that the lid is closed, and suspends the system.

A [bug](https://bugzilla.kernel.org/show_bug.cgi?id=187271) was filed against the kernel ACPI driver in November 2016. It contains a fair amount of documentation on the issue along with a workaround that seems to solve the problem.

To work around the issue, add the following to your [kernel parameters](Kernel_parameters.md):

```
button.lid_init_state=open
```

This will instruct the acpi driver to generate an extra open event when waking from suspend which will keep the system up.

You can check that the setting was acknowledged:

`# cat /sys/module/button/parameters/lid_init_state`
```
ignore [open] method disabled
```

And also view all boot parameters:

`$ cat /proc/cmdline`
```
initrd=\initramfs-linux.img ... button.lid_init_state=open
```

### Suspending

Some users are reporting the laptop immediately waking up after suspending. It appears to be XHC (USB 3.0 chip) that is causing the wakeups.

You can fix this by running

```
# echo XHC > /proc/acpi/wakeup
```

This will not persist on a restart though. To run this command on every startup, see [systemd#Writing unit files](Systemd.md#writing-unit-files).

### Suspension issues

If you have suspending stall issue, try to add a new file in `/etc/modprobe.d/` with the following contents:

```
blacklist i2c_nvidia_gpu
```

If you have an infinite suspend loop after the first time you close laptop's lid, then try adding `button.lid_init_state=open` to your [kernel parameters](Kernel_parameters.md).\[<https://bbs.archlinux.org/viewtopic.php?pid=1738818#p1738818>

If you have resume issues with suspension, try adding `acpi_sleep=nonvs` as a [kernel module parameter](Kernel_module.md#setting-module-options).

### Screen flickering / distorted / noise on the 2017 Stealth

Add the [kernel parameter](Kernel_parameters.md):

```
i915.edp_vswing=2
```

Other fixes (changing [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) settings like DRI and AccelMode) do not seem to help.

Alternatively, add the following kernel parameter:

```
intel_idle.max_cstate=1
```

This changes the power options for the kernel. This will increase the power usage as it keeps the processor on all the time. More information can be found at <https://gist.github.com/wmealing/2dd2b543c4d3cff6cab7>. It may be worth setting max_cstate as high as possible to reduce power usage. Users reports testing from 8 downward and the first one to work was `intel_idle.max_cstate=4"`.

### Possible trackpad solution for 2013 version

[Source](https://web.archive.org/web/20140912193000/https://bbs.archlinux.org/viewtopic.php?id=173356&p=2)

```
$ git clone https://github.com/aduggan/hid-rmi.git -b rb14 # and then install it
# depmod -a
```

Then [install](Help/Reading.md#installation-of-packages) the [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) packages.

Feature still not working: pinch to zoom, 3rd mouse button

> **This article or section needs expansion.** **Reason:** The SBUI works as a trackpad, but no Linux drivers currently exist. Does it even work for basic trackpad functionality? (Discuss in [Talk:Razer Blade](https://wiki.archlinux.org/title/Talk:Razer_Blade))

### pcieport PCIe bus error

You may see the following errors in [dmesg](Core_utilities.md#essentials):

```
kernel: pcieport 0000:00:1c.0: PCIe Bus Error: severity=Corrected, type=Data Link Layer, id=00e0(Transmitter ID)
kernel: pcieport 0000:00:1c.0:   device [8086:9d12] error status/mask=00001000/00002000
kernel: pcieport 0000:00:1c.0:    [12] Replay Timer Timeout
```

To avoid these log messages, add a kernel parameter:

```
pci=noaer
```

## 2013 version

### What works

[Source](https://web.archive.org/web/20140912192959/https://bbs.archlinux.org/viewtopic.php?id=173356)

- Wireless
- Switchable graphics
- Bluetooth
- Keyboard light (hardware controlled)
- UEFI boot

## See also

- [Razer peripherals](Razer_peripherals.md)
- [Wikipedia:List of Razer products#Laptops](https://en.wikipedia.org/wiki/List_of_Razer_products#Laptops)
- [The Linux Corner on Razer Insider](https://insider.razer.com/index.php?forums/linux/)
- [Razer Systems Drivers](https://drivers.razersupport.com//index.php?_m=downloads&_a=view&parentcategoryid=350&nav=0) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-16—HTTP 404\]Template:Dead·link
- [Razer laptop support](https://support.razer.com/pc/gaming-laptops)
