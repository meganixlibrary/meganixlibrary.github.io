---
title: "Dell TB16"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_TB16"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 833754
updated: "2025-05-13"
---

# Dell TB16

Dell's [TB16](https://www.dell.com/en-us/shop/dell-business-thunderbolt-dock-tb16-with-240w-adapter/apd/452-bcnu/pc-accessories) is a popular Thunderbolt Dock with power-delivery, ethernet, USB, audio, HDMI, DisplayPort, mini-DP and VGA. It generally works well in Linux when configured correctly with up-to-date firmware, but works better with some notebooks than others. If you are in the market for a new dock, you are better off purchasing Dell's newer WD19 series, which has reviewed more positively and does not suffer from the various issues reported against the TB16. See also Dell's note on their [Official TB16 Ubuntu Support](https://www.dell.com/support/kbdoc/en-uk/000143630/dell-dock-wd15-dell-thunderbolt-dock-tb16-and-tb18dc-support-for-ubuntu-16-04-operating-system) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-03-15—HTTP 404\] and its limitations.

## Configuration

### Thunderbolt Security

You should either:

- Disable Thunderbolt security in the BIOS (recommended)
- Use [boltctl](Thunderbolt.md#user-device-authorization) to temporarily authorize or permanently enroll the *dock* ***and*** *cable*.

Thunderbolt security "works" but may result in random instability, particularly system freezes on resume, and USB HID devices (mouse, keyboard) behaving erratically. It is suggested to ensure your system is completely stable before enabling this.

### Dell Type-C Dock Configuration

The TB16 is commonly used with Dell laptops, which have a special BIOS option which [may cause stability issues](https://www.reddit.com/r/sysadmin/comments/9bwqt8/dell_tb16_dock_rant_seriously_dont_buy_this_thing/). You should disable the following option:

- Dell Type-C Dock Configuration
  - Always Allow Dell Docks (uncheck this)

## Firmware Updates

### Github

A new community-driven method, mentioned in [in this github repo](https://github.com/flhofer/dell_TB16_firmware) by [flhofer](https://github.com/flhofer) , provides a new approach that lets you flash most of TB16 firmware on any Thunderbolt-equipped system.

The list of components that can be updated with this method are:

1. Synaptics MST-1 VMM3320: DP + VGA stream processing
2. Synaptics MST-2 VMM3330: mini-DP + HDMI stream processing
3. Thunderbolt TB16 Cable: Intel DSL6540 'Alpine Ridge' TB bridge
4. Thunderbolt TB16 Dock: Intel DSL6540 'Alpine Ridge' TB bridge and USB3.1
5. ASM USB controller: ASM 1042A USB 3.0 host controller

### Reddit

The firmware updates provided for Windows at Dell's [TB16 Support: Drivers](https://www.dell.com/support/home/us/en/04/product-support/product/dell-thunderbolt-dock-tb16/drivers) page include firmware that cannot be updated in Linux, such as the ASMedia USB Host Controller firmware which fixes numerous instability USB issues and Synaptics controller (DisplayPort).

To summarize [jasondclinton's post on reddit](https://www.reddit.com/r/Dell/comments/8vjqch/if_dell_pushed_out_firmware_update_v100_for_the/e1sjczx/):

1. The NVM updates to the TB controller can be flashed by Linux (using the standard nvm_nonactive nvm_authenticate sysfs interface)
2. There is no way to install the ASMedia, Synaptics, etc firmwares - so you might as well flash everything from Windows.
3. You need all the latest updates for the docker firmware updater to even see the TB16.

Ensure you have the latest:

1. BIOS firmware
2. Windows Update
3. Dell Update
4. Thunderbolt NVM firmware (for the Thunberbolt controller on your device) - should be covered by Windows & Dell updates
5. TB16 firmware updater from the [drivers page above](https://www.dell.com/support/home/us/en/04/product-support/product/dell-thunderbolt-dock-tb16/drivers).

Even after having used the firmware updater, there are still other firmwares from the same Dell support page, which supersede the versions included in the firmware updater, that should be downloaded and installed afterwards, e.g. the ASMedia driver / firmware. If in doubt, install all updates on the page.

jasondclinton also notes that the official NVM updates are often far behind Intel's latest releases (e.g. TB16's 1.0.0 firmware includes NVM 16 wherehas Intel had already released NVM 33 at time of writing). It is unknown if there is an easy way to update these independently.

## Troubleshooting

### Bus issues

Issues such as the USB bus (and all connected devices) failing when plugging/unplugging devices are improved by following all the instructions above (notably, \*disabling\* Thunderbolt Security, "Dell Type-C Dock configuration options" and firmware updates). Read the firmware updates section carefully: not all updates are possible via Linux.

Some devices behave differently in the dock vs directly on laptop's USB ports, e.g. Microsoft's keyboard receiver is erratically put to sleep, or gets stuck repeating a particular key. The un-intuitive fix for this is to disable Thunderbolt security (see note about this above).

#### Disabling PCIE power manage

Issues with the USB bus failing can also be mitigated by disabling PCIE power management in the [TLP](TLP.md) config. Create an `/etc/tlp.d/01-tb16.conf` with the following line:

```
# lspci -nnd 1b21:1142
# 3f:00.0 USB controller [0c03]: ASMedia Technology Inc. ASM1042A USB 3.0 Host Controller [1b21:1142]
RUNTIME_PM_BLACKLIST="3f:00.0"
```

Verify that you have the correct serial using `lspci` as in the comments.

Run `tlp start` as root to reload the configuration.

#### Unbinding and Rebinding

You can use this script to recover from bus failures without rebooting. Useful for laptops without great compatibility with the TB16, especially after resuming from suspend:

```
#!/bin/sh

# 0b:00.0 USB controller [0c03]: ASMedia Technology Inc. ASM1042A USB 3.0 Host Controller [1b21:1142]
SERIAL=$(lspci -Dd "1b21:1142" | awk '{ print $1 }')
DRIVER="/sys/bus/pci/drivers/xhci_hcd"

echo -n $SERIAL | sudo tee $DRIVER/unbind
sleep 4
echo -n $SERIAL | sudo tee $DRIVER/bind
```

### Blank screen on boot with Nvidia drivers

If, when using Nvidia drivers, you get a black screen on boot with the dock and 3 external monitors connected, there is a good chance the machine is trying to use the 3 external displays plus the internal display of the laptop. This can be resolved by writing a block into `~/.xinitrc` or your display manager's custom xstart scripts e.g. for SDDM the default for KDE. the file is `/usr/share/sddm/scripts/Xsetup`

`/usr/share/sddm/scripts/Xsetup`
```
xrandr --setprovideroutputsource modesetting NVIDIA-0

internaldisp="<name of laptop display>"
if [ `xrandr | grep " connected " | wc -l` -gt 3 ]; then
        xdisplays=`xrandr | grep " connected " | awk '{print $1}'`
        for xdisplay in $xdisplays; do
                if [[ "$xdisplay" == "$internaldisp"* ]]; then
                        xrandr --output $xdisplay --off
                else
                        xrandr --output $xdisplay --auto
                fi
        done
else
        xrandr --auto
fi
```

## External Links

- [Reddit r/sysadmin: Dell TB16 Dock Rant - Seriously don't buy this thing...](https://www.reddit.com/r/sysadmin/comments/9bwqt8/dell_tb16_dock_rant_seriously_dont_buy_this_thing/)
- [Reddit r/Dell: If Dell pushed out firmware update v1.00 for the TB16...](https://www.reddit.com/r/Dell/comments/8vjqch/if_dell_pushed_out_firmware_update_v100_for_the/)
