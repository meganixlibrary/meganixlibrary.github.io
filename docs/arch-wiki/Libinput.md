---
title: "libinput"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libinput"
license: "GFDL-1.3-or-later"
categories: ["Input devices"]
revision: 883939
updated: "2026-08-27"
---

# libinput

**Related articles**

- [Mouse acceleration](Mouse_acceleration.md)
- [Touchpad Synaptics](Touchpad_Synaptics.md)
- [Wayland](Wayland.md)
- [Xorg](Xorg.md)

From the [libinput](https://freedesktop.org/wiki/Software/libinput/) wiki page:

libinput is a library to handle input devices in Wayland compositors and to provide a generic X.Org input driver. It provides device detection, device handling, input device event processing and abstraction to minimize the amount of custom input code compositors need to provide the common set of functionality that users expect.

The X.Org input driver supports most regular [input devices](Xorg.md#input-devices). Particularly notable is the project's goal to provide advanced support for touch (multitouch and gesture) features of touchpads and touchscreens. See the [libinput documentation](https://wayland.freedesktop.org/libinput/doc/latest/) for more information.

## Installation

If you installed either [Xorg](Xorg.md) or [Wayland](Wayland.md), then Libinput should already be installed as a dependency; there are no necessary extra packages.

- For [Wayland](Wayland.md), the [libinput](https://archlinux.org/packages/?name=libinput) package should be installed as a dependency of any graphical environment you use that has Wayland, and no additional driver is needed.
- For [Xorg](Xorg.md), [xf86-input-libinput](https://archlinux.org/packages/?name=xf86-input-libinput) is also a dependency. It is "a thin wrapper around libinput and allows for libinput to be used for input devices in X. This driver can be used as as drop-in replacement for evdev and synaptics." [\[1\]](https://freedesktop.org/wiki/Software/libinput/). It replaces other packages used for input with X (i.e., those prefixed with `xf86-input-`).
  - You may want to install [xorg-xinput](https://archlinux.org/packages/?name=xorg-xinput) to be able to change settings at runtime.
- The [libinput-tools](https://archlinux.org/packages/?name=libinput-tools) package contains the *libinput* diagnostics tool, which can be helpful in debugging interaction with the library and your hardware - regardless of the display server in use.

## Configuration

For [Wayland](Wayland.md), there is no libinput configuration file. The configurable options depend on the progress of your desktop environment's support for them (see [#Graphical tools](Libinput.md#graphical-tools)) or by applying desktop-agnostic [udev](Udev.md) rules (see [Calibrating Touchscreen#Do it automatically via a udev rule](Calibrating_Touchscreen.md#do-it-automatically-via-a-udev-rule) and [#Via a udev rule](Libinput.md#via-a-udev-rule)). Also see the [libinput plugin system](https://wayland.freedesktop.org/libinput/doc/latest/lua-plugins.html).

For [Xorg](Xorg.md), a default configuration file for the wrapper is installed to `/usr/share/X11/xorg.conf.d/40-libinput.conf`. No extra configuration is necessary for it to autodetect keyboards, touchpads, trackpointers and supported touchscreens.

### Via xinput on Xorg

First, execute:

```
# libinput list-devices
```

It will output the devices on the system and their respective features supported by libinput.

After a [restart](Help/Reading.md#control-of-systemd-units) of the graphical environment, the devices should be managed by libinput with default configuration, if no other drivers are configured to take precedence.

See [libinput(4)](https://man.archlinux.org/man/libinput.4) for general options to set and information about allowable values. The *xinput* tool is used to view or change options available for a particular device at runtime. For example:

```
$ xinput list
```

to view all devices and determine their names and numbers. In the following, `device` is either the name or number identifying the device to operate with.

```
$ xinput list-props device
```

to view and

```
$ xinput set-prop device option setting
```

to change a setting. `option` can be either the number or the name of the option. For example, to set both options of libinput Click Method Enabled (303), either of the following can be issued:

```
$ xinput set-prop 14 303 1 1
```

or

```
$ xinput set-prop 14 "libinput Click Method Enabled" 1 1
```

### Via Xorg configuration file

See [Xorg#Using .conf files](Xorg.md#using-conf-files) for permanent option settings. [Logitech Marble Mouse#X11](Logitech_Marble_Mouse.md#x11) and [#Tapping button re-mapping](Libinput.md#tapping-button-re-mapping) illustrate examples.

Alternative drivers for [Xorg#Input devices](Xorg.md#input-devices) can generally be installed in parallel. If you intend to switch driver for a device to use libinput, ensure no legacy configuration files `/etc/X11/xorg.conf.d/` for other drivers take precedence.

> **Tip:**
> - If you have libinput and synaptics installed in parallel with default configuration (i.e. no files in `/etc/X11/xorg.conf.d` for either), synaptics will take precedence due to its higher numeric order `70-` in the default installation directory. To avoid this, you can symlink the default libinput configuration (`40-libinput.conf`) to `/etc/X11/xorg.conf.d/` where directory search order precedence over `70-synaptics.conf` will take place instead:
> ```
> # ln -s /usr/share/X11/xorg.conf.d/40-libinput.conf /etc/X11/xorg.conf.d/40-libinput.conf
> ```
>
> If you *do* have `/etc/X11/xorg.conf.d/` configuration files for both, the libinput file must be ordered second; see [Xorg#Using .conf files](Xorg.md#using-conf-files). If you want to disable libinput (and fallback to older drivers) - just remove the previously created symbolic link from `/etc/X11/xorg.conf.d/`.
> - If a configuration file seems to have no effect at all, check that it is readable by unprivileged users.

One way to check which devices are managed by libinput is the [xorg logfile](Xorg.md#general). For example, the following:

`$ grep -e "Using input driver 'libinput'" /path/to/Xorg.0.log`
```
[    28.799] (II) Using input driver 'libinput' for 'Power Button'
[    28.847] (II) Using input driver 'libinput' for 'Video Bus'
[    28.853] (II) Using input driver 'libinput' for 'Power Button'
[    28.860] (II) Using input driver 'libinput' for 'Sleep Button'
[    28.872] (II) Using input driver 'libinput' for 'AT Translated Set 2 keyboard'
[    28.878] (II) Using input driver 'libinput' for 'SynPS/2 Synaptics TouchPad'
[    28.886] (II) Using input driver 'libinput' for 'TPPS/2 IBM TrackPoint'
[    28.895] (II) Using input driver 'libinput' for 'ThinkPad Extra Buttons'
```

is a notebook without any configuration files in `/etc/X11/xorg.conf.d/`, i.e. devices are auto-detected.

Of course you can elect to use an alternative driver for one device and libinput for others. A number of factors may influence which driver to use. For example, in comparison to [Touchpad Synaptics](Touchpad_Synaptics.md) the libinput driver has fewer options to customize touchpad behaviour to one's own taste, but far more programmatic logic to process multitouch events (e.g. palm detection as well). Hence, it makes sense to try the alternative, if you are experiencing problems on your hardware with one driver or the other.

Custom configuration files should be placed in `/etc/X11/xorg.conf.d/` and following a widely used naming schema `30-touchpad.conf` is often chosen as filename.

> **Tip:** Have a look at CONFIGURATION DETAILS in `/usr/share/X11/xorg.conf.d/40-libinput.conf` for guidance and refer to the [libinput(4)](https://man.archlinux.org/man/libinput.4) manual page for a detailed description of available configuration options.

A basic configuration should have the following structure:

`/etc/X11/xorg.conf.d/30-touchpad.conf`
```
Section "InputClass"
    Identifier "devname"
    Driver "libinput"
    ...
EndSection
```

You may define as many sections as you like in a single configuration file (usually one per input device). To configure the device of your choice specify a filter by using one of the available filters from [xorg.conf(5) § INPUTCLASS_SECTION](https://man.archlinux.org/man/xorg.conf.5#INPUTCLASS_SECTION), e.g.

- `MatchIsPointer "on"` (trackpoint)
- `MatchIsKeyboard "on"`
- `MatchIsTouchpad "on"`
- `MatchIsTouchscreen "on"`

The input device can then be configured with any of the lines of [libinput(4) § CONFIGURATION_DETAILS](https://man.archlinux.org/man/libinput.4#CONFIGURATION_DETAILS). Common options include:

- `Option "Tapping" "on"`: tapping a.k.a. tap-to-click
- `Option "ClickMethod" "clickfinger"`: trackpad no longer has middle and right button areas and instead two-finger click is a context click and three-finger click is a middle click, see the [docs](https://wayland.freedesktop.org/libinput/doc/latest/clickpad-softbuttons.html#clickfinger-behavior).
- `Option "NaturalScrolling" "true"`: natural (reverse) scrolling
- `Option "ScrollMethod" "edge"`: edge (vertical) scrolling

Bear in mind that some of them may only apply to certain devices and you will need to restart X for changes to take effect.

### Via a udev rule

The [udev](Udev.md) device-manager can be used to configure hardware properties and the libinput project provides documentation for the supported [static device configuration via udev](https://wayland.freedesktop.org/libinput/doc/latest/device-configuration-via-udev.html).

The following example cherry-picks the first hardware property listed in the documentation (`LIBINPUT_CALIBRATION_MATRIX`) to create a udev rule to [calibrate a touchscreen](Calibrating_Touchscreen.md):

```
# libinput list-devices
```

Take note of the *Device:* name and *Kernel* path for the relevant input device. In this example the device `HID 02eb:114e` is at path `/dev/input/event0` and a rule is created to rotate all touchscreen input by 270 degrees:

`/etc/udev/rules.d/99-mytouchscreen-calibration.rules`
```
# Do a 270 degree rotation on the input
ENV{ID_USB_SERIAL}=="02eb_114e", ENV{LIBINPUT_CALIBRATION_MATRIX}="0 1 0 -1 0 1"
```

Then, [reload the rules](Udev.md#loading-new-rules) and test to see if your device has registered the rule:

```
# udevadm info /dev/input/event0
```

You should see your `LIBINPUT_CALIBRATION_MATRIX` listed there for the device.

Finally, either restart your machine or restart your Wayland desktop.

> **Tip:** Have a look at [#Tips and tricks](Libinput.md#tips-and-tricks) and [#Troubleshooting](Libinput.md#troubleshooting) for other common libinput examples.

### Graphical tools

There are different GUI tools:

- [GNOME](GNOME.md):
  - Control center has a basic UI. See [GNOME#Mouse and touchpad](GNOME.md#mouse-and-touchpad).
  - [gnome-tweaks](https://archlinux.org/packages/?name=gnome-tweaks) offers some additional settings.
- [Cinnamon](Cinnamon.md):
  - Similar to the GNOME UI, with more options.
- [MATE](MATE.md):
  - Mouse option available in the settings panel. Also accessible using `mate-mouse-properties`
- [KDE Plasma](KDE/installation.md#plasma):
  - Keyboard, mouse and controller devices can be configured from System Settings.
- [Xfce](Xfce.md):
  - Configured from the Mouse and Touchpad submenu in [xfce4-settings](https://archlinux.org/packages/?name=xfce4-settings).

## Tips and tricks

### Tapping button re-mapping

Swapping two- and three-finger tap for a touchpad is a straight forward example. Instead of the default three-finger tap for pasting, you can configure two-finger tap pasting by setting the `TappingButtonMap` option in your [Xorg](Xorg.md) configuration file. To set 1/2/3-finger taps to left/right/middle, set `TappingButtonMap` to `lrm`, for left/middle/right set it to `lmr`.

`/etc/X11/xorg.conf.d/30-touchpad.conf`
```
Section "InputClass"
    Identifier "touchpad"
    Driver "libinput"
    MatchIsTouchpad "on"
    Option "Tapping" "on"
    Option "TappingButtonMap" "lmr"
EndSection
```

Remember to remove `MatchIsTouchpad "on"` if your device is not a touchpad and adjust the `Identifier` accordingly.

### Manual button re-mapping

For some devices, it is desirable to change the button mapping. A common example is the use of a thumb button instead of the middle button (used in X11 for pasting) on mice where the middle button is part of the mouse wheel. You can query the current button mapping via:

```
$ xinput get-button-map device
```

where *device* is either the device name or the device ID, as returned by `xinput list`. You can freely permutate the button numbers and write them back. Example:

```
$ xinput set-button-map device 1 6 3 4 5 0 7
```

In this example, we mapped button 6 to be the middle button and disabled the original middle button by assigning it to button 0. For more information, please read about "ButtonMapping" section in [libinput(4)](https://man.archlinux.org/man/libinput.4). This may also be used for [Wayland](Wayland.md), but be aware both the *device* number and its button-map will be different. Hence, settings are not directly interchangeable.

> **Tip:** You can use *xev* (from the [xorg-xev](https://archlinux.org/packages/?name=xorg-xev) package) to find out which physical button is currently mapped to which ID.

Some devices occur several times under the same device name, with a different amount of buttons exposed.

Once a working configuration is found, there are alternative ways to make it persistent. In the following different devices are used to illustrate them.

##### xinitrc

The following is an example for reliably changing the button mapping for a Logitech Revolution MX mouse via [xinitrc](Xinit.md#xinitrc).

`~/.xinitrc`
```
...
for i in $(xinput list | grep "Logitech USB Receiver" | perl -n -e'/id=(\d+)/ && print "$1\n"')
	do if xinput get-button-map "$i" 2>/dev/null| grep -q 20; then
		xinput set-button-map "$i" 1 17 3 4 5 8 7 6 9 10 11 12 13 14 15 16 2 18 19 20
	fi
done
...
```

##### Xorg

You can use an [Xorg configuration](Xorg.md#configuration) file for the configuration. The Kensington Slimblade Trackball used in the following example has a physical scroll wheel, devices without one may need to refer the configuration for [Logitech Marble Mouse](Logitech_Marble_Mouse.md#x11).

The physical buttons of the Kensington Slimblade Trackball layout are:

```
-----------
|2(M)|8(S)|
-----------
|1(L)|3(R)|
-----------
```

So, for the left hand user, you may use the configuration below. Although the device has no scroll up and scroll down buttons, you cannot disable them in the configuration or some application will not response to the action of the wheel.

```
-----------
|2(N)|8(M)|
-----------
|1(R)|3(L)|
-----------
```

`/etc/X11/xorg.conf`
```
 Section "InputClass"
     Identifier   "Trackball"
     MatchProduct "Kensington Kensington Slimblade Trackball"
     MatchProduct "Trackball"
     Driver       "libinput"
     Option       "ButtonMapping"      "3 0 1 4 5 6 7 8 2"
 EndSection
```

### Change touchpad sensitivity

The method of finding the correct thresholds for when libinput registers a touch as DOWN and back UP again can be found [\[2\]](https://wayland.freedesktop.org/libinput/doc/latest/touchpad-pressure-debugging.html#touchpad-pressure-hwdb) in the upstream documentation.

Custom touchpad pressure values can be set via temporary local device quirks. See [\[3\]](https://wayland.freedesktop.org/libinput/doc/latest/device-quirks.html).

> **Note:** Quirks are an internal API and are not guaranteed to work in future libinput versions. Between versions 1.11 and 1.12, udev rules [\[4\]](https://wayland.freedesktop.org/libinput/doc/1.11.3/udev_config.html#hwdb) were replaced by `.quirk` files [\[5\]](https://wayland.freedesktop.org/libinput/doc/latest/device-quirks.html).

### Disable device

#### Using environment variable

The `LIBINPUT_IGNORE_DEVICE` [environment variable](Environment_variables.md) can be used to prevent initialization of a specific device. [\[6\]](https://wayland.freedesktop.org/libinput/doc/latest/device-configuration-via-udev.html#ignoring-devices) This is best set using a [udev](Udev.md) rule:

`/etc/udev/rules.d/99-libinput-ignore.rules`
```
ACTION=="add|change", device_delineation, ENV{LIBINPUT_IGNORE_DEVICE}="1"
```

where *device_delineation* delineates a specific device using udev syntax. For example, for a whole USB device you would like libinput to ignore, you could use `SUBSYSTEMS=="usb", ATTRS{idVendor}=="vendor_id", ATTRS{idProduct}=="product_id"` using the IDs from `lsusb`.

Once the file is created, udev will automatically pick up on the change (see [Udev#Loading new rules](Udev.md#loading-new-rules)); you just need to reconnect the device for the change to take place.

#### Using xinput

To disable a device such as a touchpad, first get its name with `xinput list` and then disable it with `xinput disable name`.

> **Note:**
> - It is more robust to disable it by name than by ID number. The devices may be renumbered.
> - It will be necessary to quote the name if it contains spaces.

To make it permanent, see [Autostarting](Autostarting.md).

To toggle, write a script such as [\[7\]](https://github.com/lahwaacz/Scripts/blob/master/toggle-touchpad.sh).

### Gestures

While the libinput driver already contains logic to process advanced multitouch events like swipe and pinch [gestures](https://wayland.freedesktop.org/libinput/doc/latest/gestures.html), the [Desktop environment](Desktop_environment.md) or [Window manager](Window_manager.md) might not have implemented actions for all of them yet.

#### libinput-gestures

For [EWMH](https://en.wikipedia.org/wiki/Extended_Window_Manager_Hints) (see also [wm-spec](https://www.freedesktop.org/wiki/Specifications/wm-spec/)) compliant window managers, the [libinput-gestures](https://github.com/bulletmark/libinput-gestures) utility can be used meanwhile. The program reads libinput gestures (through `libinput debug-events`) from the touchpad and maps them to gestures according to a configuration file. Hence, it offers some flexibility within the boundaries of libinput's built-in recognition.

To use it, install the [libinput-gestures](https://aur.archlinux.org/packages/libinput-gestures/) (AUR) package.

*libinput-gestures* needs access to the touchpad device. Traditionally, you can set this by adding yourself to the `input` group, but the more modern and safer approach is to [manage access dynamically](Udev.md#allowing-regular-users-to-use-devices) using udev, logind and acls. For this to work, create a file:

`/etc/udev/rules.d/71-touchpad.rules`
```
ACTION!="remove", ENV{ID_INPUT_TOUCHPAD}=="1", TAG+="uaccess"
```

The number at the beginning of the file is important: at index 70, the device property `ENV{ID_INPUT_TOUCHPAD}` might be unset, and the `uaccess` tag needs to be added before index 73 for [systemd-logind(8)](https://man.archlinux.org/man/systemd-logind.8).

You can use the default system-wide configured swipe and pinch gestures or define your own in a personal configuration file, see the [README](https://github.com/bulletmark/libinput-gestures/blob/master/README.md) for details.

If using [touchegg](Touchegg.md), uninstall the [libinput-gestures](https://aur.archlinux.org/packages/libinput-gestures/) (AUR) package to prevent conflicts (see [\[8\]](https://github.com/JoseExposito/gnome-shell-extension-x11gestures/issues/41)).

#### fusuma

[Fusuma](https://github.com/iberianpig/fusuma) is a multitouch gesture recognizer, written in [Ruby](Ruby.md), which can be used as an alternative to libinput-gestures.

Install the `fusuma` [Ruby gem](Ruby.md#rubygems):

```
$ gem install fusuma
```

Alternatively, there is also [ruby-fusuma](https://aur.archlinux.org/packages/ruby-fusuma/) (AUR).

Other than the `fusuma` [Ruby gem](Ruby.md#rubygems) you have to install the `fusuma-plugin-sendkey` [Ruby gem](Ruby.md#rubygems) or one between the [xdotool](https://archlinux.org/packages/?name=xdotool) (for X) and [ydotool](https://archlinux.org/packages/?name=ydotool) (generic: Wayland, X11, etc). Other alternatives are listed [here](https://github.com/iberianpig/fusuma#alternatives-to-xdotool).

> **Tip:** The `fusuma-plugin-sendkey` [Ruby gem](Ruby.md#rubygems) supports both X and Wayland

Then in `~/.config/fusuma/config.yml` you have to set something like:

`~/.config/fusuma/config.yml`
```
swipe:
  3:
    left:
      sendkey: 'LEFTALT+RIGHT'
    right:
      sendkey: 'LEFTALT+LEFT'
    up:
      sendkey: 'LEFTALT+LEFTSHIFT+TAB'
    down:
      sendkey: 'LEFTALT+TAB'
pinch:
  in:
    sendkey: 'LEFTALT+LEFTSHIFT+TAB'
  out:
    sendkey: 'LEFTALT+TAB'

threshold:
  swipe: 0.5
  pinch: 0.2

interval:
  swipe: 0.2
  pinch: 0.2
```

Or for `xdotool`:

`~/.config/fusuma/config.yml`
```
swipe:
  3:
    left:
      command: 'xdotool key alt+Right'
    right:
      command: 'xdotool key alt+Left'
    up:
      command: 'xdotool key ctrl+shift+plus'
    down:
      command: 'xdotool key ctrl+minus'
pinch:
  in:
    command: 'xdotool key ctrl+shift+plus'
  out:
    command: 'xdotool key ctrl+minus'

threshold:
  swipe: 0.5
  pinch: 0.2

interval:
  swipe: 0.2
  pinch: 0.2
```

Same thing for `ydotool`.

The swipe threshold is important for not swiping back too many pages.

Notice that the configure is for three fingers swipe. Two fingers swipe is not supported [\[9\]](https://github.com/iberianpig/fusuma/issues/104#issuecomment-434742767).

#### Gebaar

[Gebaar](https://github.com/Coffee2CodeNL/gebaar-libinput) is another gesture recognizer. Unlike Fusuma, it does not support pinching (support is planned in the future though) and thresholds, but in addition to swiping left, right, up and down with 3/4 fingers, it also supports diagonal swipes, which Fusuma does not.

There is a fork of gebaar at [Gebaar](https://github.com/Osleg/gebaar-libinput) which could be installed through [gebaar-libinput-git](https://aur.archlinux.org/packages/gebaar-libinput-git/) (AUR) which supports pinch gestures and adds additional features to original gebaar. Take in mind that this version is currently under active development and introduces configuration changes which makes it incompatable to original [Gebaar](https://github.com/Coffee2CodeNL/gebaar-libinput)

#### GnomeExtendedGestures

For deeper integration with GNOME, there is [GnomeExtendedGestures](https://github.com/mpiannucci/GnomeExtendedGestures) ([gnome-shell-extension-extended-gestures-git](https://aur.archlinux.org/packages/gnome-shell-extension-extended-gestures-git/) (AUR)). Three finger horizontal and vertical gestures can be configured to perform gnome-shell actions (such as toggling the application overview or cycling between them).

### Scroll with mouse by holding a button

There is a nice trick to optimize scrolling with a mouse or trackball by holding a mouse button (like right or middle button, or some other if the mouse has more buttons) and moving the mouse. Very useful in case your mouse does not have the mouse wheel (often the case with the trackballs). To do that one has to set `ScrollMethod` to `button` and specify the mouse button in the `ScrollButton` option for the action. Here is an example for configuration to achieve that:

`/etc/X11/xorg.conf.d/00-mouse.conf`
```
Section "InputClass"
    Identifier "system-mouse"
    MatchIsPointer "on"
    Option "ScrollMethod" "button"
    Option "ScrollButton" "3"
EndSection
```

For Wayland please consult the documentation of your specific compositor.

#### Natural mouse button scrolling

If you want the mouse button scrolling to behave more like a naturally scrolling touchpad but keep the normal wheel behavior as with `xf86-input-evdev`, this cannot be achieved through the libinput API - <https://wayland.freedesktop.org/libinput/doc/latest/scrolling.html#natural-scrolling-vs-traditional-scrolling> is a per-device property.

If your Wayland compositor allows loading [Lua plugins](https://wayland.freedesktop.org/libinput/doc/latest/lua-plugins.html), you can forego the natural scrolling setting and invert both axis:

`/etc/libinput/plugins/invert-axis-on-button.lua`
```
# This plugin inverts the on-button wheel emulation (natural scrolling)
# regardless of the devices natural scrolling setting

libinput:register({1})

wheel_button = evdev.BTN_EXTRA
button_state = 0

function frame(_, frame, timestamp)
    local events = {}
    for _, v in ipairs(frame) do
        if v.usage == evdev.REL_Y and button_state == 1 then
            v.value = -v.value
        elseif v.usage == evdev.REL_X and button_state == 1 then
            v.value = -v.value
        elseif v.usage == wheel_button then
            button_state = v.value
        end
        table.insert(events, v)
    end
    return events
end

function device_new(device)
    local usages = device:usages()
    if usages[evdev.REL_WHEEL] then
        if not usages[wheel_button] then
            device:enable_evdev_usage(wheel_button)
        end
        device:connect("evdev-frame", frame)
    end
end

libinput:connect("new-evdev-device", device_new)
```

On Xorg simply use `xf86-input-evdev` and

`/etc/X11/xorg.conf.d/10-mouse.conf`
```
Section "InputClass"
	Identifier "evdev pointer catchall"
	MatchIsPointer "on"
	MatchDevicePath "/dev/input/event*"
	Driver		"evdev"
	Option      "EmulateWheel"				"true"
	Option      "EmulateWheelButton"		"9"
	Option      "EmulateWheelInertia"		"3"
	Option      "EmulateWheelTimeout"		"80"
	Option      "XAxisMapping"				"6 7"
	Option      "YAxisMapping"				"5 4"
	# … other options from https://man.archlinux.org/man/evdev.4
EndSection
```

### Mouse wheel scrolling speed scaling

For some mice, especially when using on a [HiDPI](HiDPI.md) desktop, the wheel scrolls too slow. A [patch](https://gitlab.freedesktop.org/xorg/driver/xf86-input-libinput/-/merge_requests/12) is submitted to libinput but it has not been accepted. There is a third-party [xf86-input-libinput](https://github.com/archlinuxcn/repo/tree/d0eb728b38450b47a4913539193a58fb523cc255/archlinuxcn/xf86-input-libinput-oldherl) that incorporates this patch.

This patch introduces a new property `libinput Scroll Distance Scale` to mice, and you can set a scaling factor like

```
$ xinput --set-prop 'device_name' 'libinput Scroll Distance Scale' 2.5 2.5
```

where the `device_name` is the name of your mouse device, listed in `xinput --list`. `2.5 2.5` are the scaling factors, for x- and y-axis, respectively.

Alternatively, install [libinput-multiplier](https://aur.archlinux.org/packages/libinput-multiplier/) (AUR) and restart [Xorg](Xorg.md), then enlarge y-axis scroll distance to 6 times by

```
$ echo 6 > /tmp/libinput_discrete_deltay_multiplier
```

Here is an [example](https://github.com/tkkcc/libinput_patch#change-with-focused-window) to modify the scaling factor upon focusing change

### Enable the touchpad while typing

By default, libinput disables the mousepad when typing. This is conflicting for some software such as [Inkscape](List_of_applications/Multimedia/image.md#vector-graphics-editors) which has keybindings that require mouse movement while a key is pressed. One way to enable the touchpad while typing is by adding the following line to the `InputClass` section of `/etc/X11/xorg.conf.d/30-touchpad.conf`:

```
Section "InputClass"
    ...
    Option "DisableWhileTyping" "0"
EndSection
```

The same effect can alternatively be accomplished using [xinput](Xinput.md). The property may be named something like `libinput Disable While Typing Enabled`.

### Disable/remap extra buttons on Wayland

On Wayland remappings may be done with the [udev hardware database](Udev.md#hardware-database).

Execute `evtest` as root ([evtest](https://archlinux.org/packages/?name=evtest) package), then select a mouse device to find device identifiers and monitor events to find button codes to disable them [#Via a udev rule](Libinput.md#via-a-udev-rule). For example:

`/etc/udev/hwdb.d/99-mouse-disable-buttons.hwdb`
```
# Target mouse by name glob.
# Disable "Back" and "Forward" buttons.
#
evdev:name:*Precision Evo*:*
 KEYBOARD_KEY_90004=reserved
 KEYBOARD_KEY_90005=reserved
```

Run commands to apply changes:

```
# systemd-hwdb update
# udevadm trigger /dev/input/event*
```

Buttons also can be remapped instead of disabling:

`/etc/udev/hwdb.d/99-mouse-remap-buttons.hwdb`
```
# Exact device match.
# See `cat /sys/class/input/event${NUM}/device/modalias`
# (Replace ${NUM} with corresponding index)
#
# Swap "Back" and "Forward" buttons.
# Set `btn_middle` to bind the buttons to middle mouse button instead. 
#
evdev:input:b0005v17EFp60F3e0306:*
 KEYBOARD_KEY_90004=btn_extra
 KEYBOARD_KEY_90005=btn_side
```

## Troubleshooting

First, see whether executing `libinput debug-events` can support you in debugging the problem, see [libinput-debug-events(1)](https://man.archlinux.org/man/libinput-debug-events.1) for options.

Some inputs require kernel support. The tool *evemu-describe* from the [evemu](https://archlinux.org/packages/?name=evemu) package can be used to check:

Compare its output ([for example](https://web.archive.org/web/20160312105932/http://ix.io/m6b)) with [a supported trackpad](https://github.com/whot/evemu-devices/blob/master/touchpads/SynPS2%20Synaptics%20TouchPad-with-scrollbuttons.events). i.e. a couple of ABS\_ axes, a couple of ABS_MT axes and no REL_X/Y axis. For a clickpad the `INPUT_PROP_BUTTONPAD` property should also be set, if it is supported.

### Touchpad not working in GNOME

Ensure the touchpad events are being sent to the GNOME desktop by running the following command:

```
$ gsettings set org.gnome.desktop.peripherals.touchpad send-events enabled
```

Additionally, GNOME may override certain behaviors, like turning off Tapping and forcing Natural Scrolling. In this case the settings must be adapted using GNOMEs `gsettings` command line tool or a graphical frontend of your choice. For example if you wish to enable *Tapping* and disable *Natural Scrolling* for your user, adjust the touchpad key-values like the following:

```
$ gsettings set org.gnome.desktop.peripherals.touchpad tap-to-click true
$ gsettings set org.gnome.desktop.peripherals.touchpad natural-scroll false
```

### Inertial scrolling does not work in KDE

The feature is currently not implemented, see [KDE bug 456383](https://bugs.kde.org/show_bug.cgi?id=456383). As a workaround for Chromium-based browsers, install the [SmoothScroll](https://chrome.google.com/webstore/detail/smoothscroll/nbokbjkabcmbfdlbddjidfmibcpneigj) extension.

### Keys stuck after entering tablet mode

On some Tablet PCs (notably Lenovo Yogas), holding a keyboard key while entering the tablet mode can cause the key be stuck until the tablet mode is disabled. It is sometimes possible to fix this behavior by modifying libinput quirks files. See [Issue 914](https://gitlab.freedesktop.org/libinput/libinput/-/issues/914).

For example, find the name of the keyboard device:

`# libinput list-devices`
```
...
Device:           AT Translated Set 2 keyboard
Kernel:           /dev/input/event3
Capabilities:     keyboard
...
```

Then, create an override file:

`/etc/libinput/local-overrides.quirks`
```
[Lenovo Thinkpad Yoga]
MatchName=AT Translated Set 2 keyboard
ModelTabletModeNoSuspend=0
```

`ModelTabletModeNoSuspend=0` disables behavior that causes the bug. Consult [Device quirks](https://wayland.freedesktop.org/libinput/doc/latest/device-quirks.html) for information about configuration format and Match directives that select the device to configure. It is often possible to create an override file based on an existing quirks entry for your particular device. Default quirks files can be found in `/usr/share/libinput/`.

## See also

- [libinput Wayland documentation](https://wayland.freedesktop.org/libinput/doc/latest/index.html)
- [FOSDEM 2015 - libinput](https://archive.fosdem.org/2015/schedule/event/libinput/attachments/slides/591/export/events/attachments/libinput/slides/591/libinput_xorg.pdf) - Hans de Goede on goals and plans of the project
- [Peter Hutterer's Blog](https://who-t.blogspot.com.au/) - numerous posts on libinput from one of the project's hackers
- [Talk by the primary libinput maintainer](https://www.youtube.com/watch?v=HllUoT_WE7Y) outlining the history and state (as of 2020) of Linux input device handling
- [Blog post by the libinput maintainer](https://who-t.blogspot.com/2018/07/why-its-not-good-idea-to-handle-evdev.html) outlining the rationale for libinput
