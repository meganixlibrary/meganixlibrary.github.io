---
title: "Gamepad: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gamepad#Configuration"
license: "GFDL-1.3-or-later"
aliases: ["Joy2key"]
categories: ["Input devices", "Gaming"]
revision: 887921
updated: "2026-10-15"
part_of: "Gamepad.md"
---

# Gamepad: Configuration

## Testing

Once the modules are loaded, you should be able to find a new device: `/dev/input/js0` and a file ending with `-event-joystick` in `/dev/input/by-id` directory. You can simply `cat` those devices to see if the joystick works — move the stick around, press all the buttons - you should see mojibake printed when you move the sticks or press buttons.

If you get a permission error, see [#Device permissions](troubleshooting.md#device-permissions).

If you are not able to find the aforementioned input devices for your gamepad, you might try to force USBHID driver to handle the gamepad with the following command (where `VID` and `PID` are the vendor ID and product ID of your gamepad retrievable using *lsusb* from [usbutils](https://archlinux.org/packages/?name=usbutils)). Make sure to physically reconnect your device after running this command.

```
# printf 'VID PID' > /sys/bus/usb/drivers/usbhid/new_id
```

[Wine](../Wine.md) uses SDL for both DirectInput and XInput emulation, with evdev as a fallback. You can test them with `wine control joy.cpl`. For PlayStation 4 and 5 controllers, see [#Using with Wine](specific-devices.md#using-with-wine).

### Joystick API

There are a lot of applications that can test this old API, `jstest` from the [joyutils](https://archlinux.org/packages/?name=joyutils) package is the simplest one. If the output is unreadable because the line printed is too long you can also use graphical tools. KDE Plasma has a built in one in *System Settings > Input Devices > Game Controller*. There is [jstest-gtk-git](https://aur.archlinux.org/packages/jstest-gtk-git/) (AUR) as an alternative.

Use of `jstest` is fairly simple, you just run `jstest /dev/input/js0` and it will print a line with state of all the axes (normalised to `{-32767,32767}`) and buttons.

After you start `jstest-gtk`, it will just show you a list of joysticks available, you just need to select one and press Properties.

### evdev API

The 'evdev' API can be tested using `evtest` from [evtest](https://archlinux.org/packages/?name=evtest) or `evtest-qt` from [evtest-qt-git](https://aur.archlinux.org/packages/evtest-qt-git/) (AUR).

To test force feedback on the device, use `fftest` from [linuxconsole](https://archlinux.org/packages/?name=linuxconsole):

```
$ fftest /dev/input/by-id/usb-*event-joystick
```

### SDL APIs

Install [sdl-jstest-git](https://aur.archlinux.org/packages/sdl-jstest-git/) (AUR). If more than one controller is connected, use `sdl2-jstest --list` to get their ID.

To test the `SDL_Joystick` API on device index 0:

```
$ sdl2-jstest --test 0
```

To test the `SDL_GameController` API instead:

```
$ sdl2-jstest --gamecontroller 0
```

### HTML5 Gamepad API

Go to <https://gamepad-tester.com/>. Currently, testing vibration and producing a visual of the gamepad is supported in [Chromium](../Chromium.md) but not [Firefox](../Firefox.md). Additionally, as of version 107.0.5304.121-1, Chromium can read Joystick devices but not evdev.

## Setting up deadzones and calibration

> **This article or section needs expansion.** **Reason:** Describe calibration instructions for evdev (Discuss in [Talk:Gamepad#Unclear instructions on how to calibrate](https://wiki.archlinux.org/title/Talk:Gamepad#Unclear_instructions_on_how_to_calibrate))

If you want to set up the deadzones (or remove them completely) of your analog input you have to do it separately for the xorg (for mouse and keyboard emulation), Joystick API and evdev API.

### Wine deadzones

Add the following registry entry and set it to a string from `0` to `10000` (affects all axes):

```
HKEY_CURRENT_USER\Software\Wine\DirectInput\DefaultDeadZone
```

See [Useful Registry Keys](https://gitlab.winehq.org/wine/wine/-/wikis/Useful-Registry-Keys).

### Xorg deadzones

Add a similar line to `/etc/X11/xorg.conf.d/51-joystick.conf` (create if it does not exist):

`/etc/X11/xorg.conf.d/51-joystick.conf`
```
Section "InputClass"
    Option "MapAxis1" "deadzone=1000"
EndSection
```

`1000` is the default value, but you can set anything between `0` and `30000`. To get the axis number see the "Testing Your Configuration" section of this article. If you already have an option with a specific axis just type in the `deadzone=value` at the end of the parameter separated by a space.

### Joystick API deadzones and calibration

The easiest way is using *jstest-gtk* from [jstest-gtk-git](https://aur.archlinux.org/packages/jstest-gtk-git/) (AUR). Select the joystick you want to edit, click the *Properties* button. On this new window, click the *Calibration* button (**do not** click *Start Calibration* after that). You can then set the `CenterMin` and `CenterMax` values, which control the center deadzone, and `RangeMin` and `RangeMax`, which control the end of throw deadzones. Note that the calibration settings are applied when the application opens the device, so you need to restart your game or test application to see updated calibration settings.

After you set the deadzones, you also can create an [udev](../Udev.md) rule to make all changes permanent:

First, grab the vendor id of your joystick (replace `X` with your joystick's number, it is usually `0`):

```
$ udevadm info -q property --property ID_VENDOR_ID --value /dev/input/jsX
```

Also grab the model id:

```
$ udevadm info -q property --property ID_MODEL_ID --value /dev/input/jsX
```

If the commands above give you an empty output, it could be because your controller is connected via Bluetooth, making these unique attributes only visible on the parent device(s). To mitigate this, you could try finding other unique attributes by running:

```
$ udevadm info -a /dev/input/jsX
```

This will list all available attributes from your device (and parent devices). So, for example, if the parent device of your joystick has the attribute `ATTRS{uniq}=="a0:b1:c2:d3:e4:f5"`, or maybe both `ATTRS{idVendor}=="054c"` and `ATTRS{idProduct}=="09cc"`, then you can use these instead of `ENV{ID_VENDOR_ID}` and `ENV{ID_MODEL_ID}` in the *udev* rule below.

You can also have both rules at the same time, just separate them with a new line.

Anyway, now use *jscal* to dump the new calibration settings of your joystick:

```
$ jscal -p /dev/input/jsX
```

Now, modify this *udev* rule with the values you got:

`/etc/udev/rules.d/85-jscal-custom-calibration.rules`
```
ACTION=="add", KERNEL=="js[0-9]*", ENV{ID_VENDOR_ID}=="054c", ENV{ID_MODEL_ID}=="09cc", RUN+="/usr/bin/jscal -s 1,1,1,1 /dev/input/js%n"
```

This rule will automatically run `/usr/bin/jscal -s 1,1,1,1 /dev/input/js%n` whenever you connect a joystick with vendor id `054c` and model id `09cc`. The `/dev/input/js%n` part is required to automatically determine the correct joystick, so **do not** remove it.

Finally, [load](../Udev.md#loading-new-rules) this new *udev* rule.

### evdev API deadzones and calibration

The *evdev-joystick* tool from the [linuxconsole](https://archlinux.org/packages/?name=linuxconsole) package can be used to view and change deadzones and calibration for `evdev` API devices.

To view your device configuration:

```
$ evdev-joystick --showcal /dev/input/by-id/usb-*-event-joystick
```

To change the deadzone for a particular axis, use a command like:

```
$ evdev-joystick --evdev /dev/input/by-id/usb-*-event-joystick --axis 0 --deadzone 0
```

To set the same deadzone for all axes at once, omit the `--axis 0` option.

Use udev rules file to set them automatically when the controller is connected.

Note that inside the kernel, the value is called `flatness` and is set using the `EVIOCSABS` `ioctl`.

Default configuration will look like similar to this:

`$ evdev-joystick --showcal /dev/input/by-id/usb-Madcatz_Saitek_Pro_Flight_X-55_Rhino_Stick_G0000090-event-joystick`
```
Supported Absolute axes:
   Absolute axis 0x00 (0) (X Axis) (min: 0, max: 65535, flatness: 4095 (=6.25%), fuzz: 255)
   Absolute axis 0x01 (1) (Y Axis) (min: 0, max: 65535, flatness: 4095 (=6.25%), fuzz: 255)
   Absolute axis 0x05 (5) (Z Rate Axis) (min: 0, max: 4095, flatness: 255 (=6.23%), fuzz: 15)
   Absolute axis 0x10 (16) (Hat zero, x axis) (min: -1, max: 1, flatness: 0 (=0.00%), fuzz: 0)
   Absolute axis 0x11 (17) (Hat zero, y axis) (min: -1, max: 1, flatness: 0 (=0.00%), fuzz: 0)
```

While a more reasonable setting would be achieved with something like this (repeat for other axes):

`$ evdev-joystick --evdev /dev/input/by-id/usb-Madcatz_Saitek_Pro_Flight_X-55_Rhino_Stick_G0000090-event-joystick --axis 0 --deadzone 512`
```
Event device file: /dev/input/by-id/usb-Madcatz_Saitek_Pro_Flight_X-55_Rhino_Stick_G0000090-event-joystick
 Axis index to deal with: 0
 New dead zone value: 512
 Trying to set axis 0 deadzone to: 512
   Absolute axis 0x00 (0) (X Axis) Setting deadzone value to : 512
 (min: 0, max: 65535, flatness: 512 (=0.78%), fuzz: 255)
```

If you set custom deadzones, remember that SDL applications will ignore that value unless you run them with `SDL_JOYSTICK_LINUX_DEADZONES=1`.

### xboxdrv deadzones and calibration

Example command for creating a virtual Xbox 360 controller, with the `Y1` axis set with deadzone `4000`, minimum readable value `-32768`, center `128`, and maximum `29000`.

```
# xboxdrv --deadzone 4000 --calibration Y1=-32768:128:29000
```

See [xboxdrv(1) § AXIS FILTER](https://manned.org/man/xboxdrv#head6) for more options.

## Disable joystick from controlling mouse

If you want to play games with your gamepad, you might want to disable its joystick control over mouse cursor.

The simplest way is to disable the mouse device in the [desktop environment](../Desktop_environment.md) settings. Otherwise, edit `/etc/X11/xorg.conf.d/51-joystick.conf` (create if it does not exists) so that it looks like this:

`/etc/X11/xorg.conf.d/51-joystick.conf`
```
Section "InputClass"
        Identifier "joystick catchall"
        MatchIsJoystick "on"
        MatchDevicePath "/dev/input/event*"
        Driver "joystick"
        Option "StartKeysEnabled" "False"
        Option "StartMouseEnabled" "False"
EndSection
```

## Using gamepad to send keystrokes

Some of the generic [input remap utilities](../Input_remap_utilities.md), such as Input Remapper, work for mapping gamepad buttons to keyboard keys. Gamepad-specific tools for this include:

- [qjoypad](https://aur.archlinux.org/packages/qjoypad/) (AUR)
- [antimicrox](https://archlinux.org/packages/?name=antimicrox)
- [sc-controller](https://archlinux.org/packages/?name=sc-controller)
- [steam](https://archlinux.org/packages/?name=steam) - see [Steam#Steam Input](../Steam.md#steam-input)

All work well without the need for additional X.org configuration.

### Xorg configuration example

This is a good solution for systems where restarting Xorg is a rare event because it is a static configuration loaded only on X startup. The example runs on a [Kodi](../Kodi.md) media PC, controlled with a Logitech Cordless RumblePad 2. Due to a problem with the d-pad (a.k.a. "hat") being recognized as another axis, [Joy2key](../Gamepad.md) was used as a workaround. Since [kodi](https://archlinux.org/packages/?name=kodi) version 11.0 and [joy2key](https://aur.archlinux.org/packages/joy2key/) (AUR) 1.6.3-1, this setup no longer worked and the following was created for letting Xorg handle joystick events.

First, [install](../Help/Reading.md#installation-of-packages) the [xf86-input-joystick](https://aur.archlinux.org/packages/xf86-input-joystick/) (AUR) package. Then, create an X configuration file:

`/etc/X11/xorg.conf.d/51-joystick.conf`
```
Section "InputClass"
  Identifier "Joystick hat mapping"
  Option "StartKeysEnabled" "True"
  #MatchIsJoystick "on"
  Option "MapAxis5" "keylow=113 keyhigh=114"
  Option "MapAxis6" "keylow=111 keyhigh=116"
 EndSection
```

> **Note:** The `MatchIsJoystick "on"` line does not seem to be required for the setup to work, but you may want to uncomment it.

## Remapping of gamepad buttons and more

With some programs you can also configure your gamepad further, including the following potential features:

- Remapping buttons and axes.
  - Assigning mapping profiles to different games.
- Emulating a different type of gamepad. Some software can often behave better when given an Xbox 360 Controller, as this is a very common controller that many games have been tested with.
- Additional functionality such as Macros, On-Screen-Displays etc.

List of software:

- **SC Controller** — Open-source software supporting button remapping and Xbox 360 Controller emulation.
  <https://github.com/Ryochan7/sc-controller> || [sc-controller](https://archlinux.org/packages/?name=sc-controller)

- **[Steam](../Steam.md)** — Proprietary storefront whose client supports rebinding gamepad inputs via [Steam Input](https://partner.steamgames.com/doc/features/steam_controller). When enabled, Steam exposes a Steam Controller to games that opt into the Steam Input API, as well as an emulated Xbox 360 Controller to games using traditional gamepad APIs. See [Steam#Steam Input](../Steam.md#steam-input) for further details.
  <https://store.steampowered.com/about/> || [steam](https://archlinux.org/packages/?name=steam)

- **xboxdrv** — Xbox 360 controller driver which supports emulating the controller from a different input controller. See [#Mimic Xbox 360 controller](configuration.md#mimic-xbox-360-controller). It is also a flexible option for remapping and calibration.
  <https://github.com/xiota/xboxdrv> || [xboxdrv](https://aur.archlinux.org/packages/xboxdrv/) (AUR)

### Remapping of gamepad on SDL2 applications

Gamepads can be remapped for SDL2 applications using the `SDL_GAMECONTROLLERCONFIG` environment variable. For each line, it includes the gamepad's GUID, a name, button / axis mappings and a platform. The controller's GUID can be retrieved by installing [sdl-jstest-git](https://aur.archlinux.org/packages/sdl-jstest-git/) (AUR) and then running `sdl2-jstest --list`.

For example, to map Microsoft Xbox 360 controllers with different GUIDs:

`~/.bashrc`
```
export SDL_GAMECONTROLLERCONFIG="
030000005e0400008e02000001000000,Microsoft Xbox 360,a:b0,b:b1,back:b6,dpdown:h0.1,dpleft:h0.2,dpright:h0.8,dpup:h0.4,leftshoulder:b4,leftstick:b9,lefttrigger:a2,leftx:a0,lefty:a1,rightshoulder:b5,rightstick:b10,righttrigger:a5,rightx:a3,righty:a4,start:b7,x:b2,y:b3,platform:Linux,
030000005e0400008e02000004010000,Microsoft Xbox 360,a:b0,b:b1,back:b6,dpdown:h0.4,dpleft:h0.8,dpright:h0.2,dpup:h0.1,guide:b8,leftshoulder:b4,leftstick:b9,lefttrigger:a2,leftx:a0,lefty:a1,rightshoulder:b5,rightstick:b10,righttrigger:a5,rightx:a3,righty:a4,start:b7,x:b2,y:b3,platform:Linux,
"
```

Some apps extract mapping information from a `gamecontrollerdb.txt` file. It can be edited graphically with [controllermap](https://aur.archlinux.org/packages/controllermap/) (AUR). An up to date database can be found on [\[1\]](https://github.com/gabomdq/SDL_GameControllerDB).

### Mimic Xbox 360 controller

[#xboxdrv](specific-devices.md#xboxdrv) can be used to make any controller register as an Xbox 360 controller with the `--mimic-xpad` switch. This may be desirable for games that support Xbox 360 controllers out of the box, but have trouble detecting or working with other gamepads.

You can mimic an Xbox 360 controller with the following command:

```
$ xboxdrv --evdev /dev/input/event* --evdev-absmap ABS_RX=X2 --evdev-keymap BTN_THUMB2=a,BTN_THUMB=b,BTN_PINKIE=rt --mimic-xpad
```

The above example is incomplete. It only maps one axis and 3 buttons for demonstration purposes. Use `xboxdrv --help-button` to see the names of the Xbox controller buttons and axes and bind them accordingly by expanding the command above. Axes mappings should go after `--evdev-absmap` and button mappings follow `--evdev-keymap` (comma separated list; no spaces).

By default, `xboxdrv` outputs all events to the terminal. You can use this to test that the mappings are correct. Append the `--silent` option to keep it quiet.
