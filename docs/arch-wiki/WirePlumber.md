---
title: "WirePlumber"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/WirePlumber"
license: "GFDL-1.3-or-later"
categories: ["Multimedia"]
revision: 887718
updated: "2026-10-14"
---

# WirePlumber

**Related articles**

- [PipeWire](PipeWire.md)

[WirePlumber](https://pipewire.pages.freedesktop.org/wireplumber) is a powerful session and policy manager for [PipeWire](PipeWire.md). Based on a modular design, with Lua plugins that implement the actual management functionality, it is highly configurable and extendable.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [wireplumber](https://archlinux.org/packages/?name=wireplumber) package. Any conflicting PipeWire Session Managers will be uninstalled.

WirePlumber uses systemd [user units](Systemd/User.md) to manage the server.

## Configuration

### Configuration file layout

[WirePlumber's configuration](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration.html) comprises global PipeWire-flavored JSON objects such as `context` and `alsa_monitor` that are modified to change its behavior. The configuration files are read from `~/.config/wireplumber/` (user configuration), `/etc/wireplumber/` (global configuration), and then `/usr/share/wireplumber/` (stock configuration).

WirePlumber starts by reading the [main configuration file](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/conf_file.html). This is a JSON-like file that sets up the PipeWire context, [SPA plugins](https://docs.pipewire.org/page_spa_plugins.html), modules, and components.

The single-instance configuration file at `/usr/share/wireplumber/wireplumber.conf` is the default configuration, which includes the functionality of all the other configurations within one process. See the documentation for the [ALSA objects](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/alsa.html), ["access" objects](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/access.html) and [Bluetooth objects](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/bluetooth.html).

### Modifying the configuration

The recommended way to configure WirePlumber is to add an [SPA-JSON](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/conf_file.html#the-spa-json-format) file to the appropriate `wireplumber.conf.d/` directory within `/etc/wireplumber/` or `~/.config/wireplumber/`.

User configuration files have a higher priority than system files. Configuration files with the same name but in a lower priority location will be ignored. Within each configuration directory, the individual files are opened in alphanumerical order. See the [documentation](https://pipewire.pages.freedesktop.org/wireplumber/daemon/locations.html#config-locations) for details.

### Obtain interface name for rules matching

In the configuration, you need to specify `matches` rules with a property from an [object](https://docs.pipewire.org/page_objects_design.html) of the interface you want to configure.

Use the command `wpctl status` to show all objects managed by WirePlumber. Find the `ID` assigned to the target interface. Then use command `wpctl inspect ID` to get a needed property.

For example, if your target interface is `HD Audio Controller Analog Stereo`, consider the following output:

`$ wpctl status`
```
PipeWire 'pipewire-0' [0.3.56, user@hostname, cookie:1163266174]

Audio
 ├─ Devices:
 │      42. HD Audio Controller                 [alsa]
 │     105. USB PnP Audio Device                [alsa]
 │
 ├─ Sinks:
 │  *   48. HD Audio Controller Analog Stereo   [vol: 0.50]
 │
 ├─ ...
 │
 ├─ Sources:
 │  *  101. USB PnP Audio Device Mono           [vol: 0.74]
 │
 └─ ...
```

the interface `ID` is `48`.

Then use the inspect command to view the object's detail and list all properties in that object:

`$ wpctl inspect 48`
```
id 48, type PipeWire:Interface:Node
    ...
    device.api = "alsa"
    device.class = "sound"
  * device.id = "42"
    device.profile.description = "Analog Stereo"
    device.profile.name = "analog-stereo"
    ...
  * factory.id = "18"
    factory.mode = "merge"
    factory.name = "api.alsa.pcm.sink"
    ...
  * media.class = "Audio/Sink"
  * node.description = "HD Audio Controller Analog Stereo"
  * node.name = "alsa_output.pci-0000_08_00.4.analog-stereo"
  * node.nick = "ALC1220 Analog"
    ...
  * object.path = "alsa:pcm:1:front:1:playback"
  * object.serial = "49"
    ...
```

Choose a property that is unique and stable for use in `matches` rules. The `device.name` or `node.name` properties are recommended.

Avoid using `device.id`, as it is dynamic and may change between sessions.

Regular expressions and multiple property `matches` are supported; see the `Working with rules` section in the [official documentation](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/modifying_configuration.html#working-with-rules) for details.

> **Note:**
> - Two important object types for most users:
>   - The **Device** object equivalent to an *ALSA Card*.
>   - The **Node** object equivalent to an *ALSA Device*.
> - The [PipeWire virtual devices](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Virtual-Devices) stream class indicated by the `media.class` property. See classification logic in the [WirePlumber Linking Policy introduction](https://pipewire.pages.freedesktop.org/wireplumber/policies/linking.html#introduction).
> - WirePlumber use the PCM name to populate `node.nick` property. On HDA cards using UCM, this allows distinct outputs (analog, HDMI, etc.) to be exposed as separate `Nodes` with descriptive nicknames, even when they share a single profile.

> **Tip:**
> - If you have trouble finding the interface, use the PipeWire command `pw-top` to see the list of currently active `devices` and `nodes`.
> - A similar inspection command in PipeWire is `pw-cli info ID`.

### Changing a device/node property

To change a device or node property, such as its description or nick, you must create an [SPA-JSON](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/conf_file.html#the-spa-json-format) file and add it into `/etc/wireplumber/` or `~/.config/wireplumber/` under the proper path and name.

For instance, to change the description of an ALSA node, you would create a file such as:

`/etc/wireplumber/wireplumber.conf.d/device-rename.conf (or ~/.config/wireplumber/wireplumber.conf.d/device-rename.conf)`
```
monitor.alsa.rules = [
  {
    matches = [
      {
        node.name = "alsa_output.pci-0000_00_1f.3.output_analog-stereo"
      }
    ]
    actions = {
      update-props = {
        node.description = "Laptop"
      }
    }
  }
]
```

If instead you wish to change something on a Bluetooth node or device, you could create a file such as:

`/etc/wireplumber/wireplumber.conf.d/bluez-rename.conf (or ~/.config/wireplumber/wireplumber.conf.d/bluez-rename.conf)`
```
monitor.bluez.rules = [
  {
    matches = [
      {
        node.name = "bluez_output.02_11_45_A0_B3_27.a2dp-sink"
      }
    ]
    actions = {
      update-props = {
        node.nick = "Headphones"
      }
    }
  }
]
```

The properties that you can change as well as the matching rules to select devices or nodes are documented at [ALSA configuration](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/alsa.html) and [Bluetooth configuration](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/bluetooth.html).

### Disable a device/node

Any devices or nodes can be disabled by setting the property `device.disabled` for devices or `node.disabled` for nodes:

`/etc/wireplumber/wireplumber.conf.d/alsa-disable.conf (or ~/.config/wireplumber/wireplumber.conf.d/alsa-disable.conf)`
```
monitor.alsa.rules = [
  {
    matches = [
      {
        device.name = "alsa_card.pci-0000_08_00.4"
      }
    ]
    actions = {
      update-props = {
         device.disabled = true
      }
    }
  }
]
```

Find a unique identifier for your device or node as seen in [#Obtain interface name for rules matching](WirePlumber.md#obtain-interface-name-for-rules-matching). In this example, matching is done based on the `device.name`, but it can also be done for any other identifying property, such as `node.nick`.

> **Note:** Keep in mind that if you match for a node property instead of a device property, you will have to use `node.disabled` instead of `device.disabled`.

A common use case, for example, is disabling a graphics card's HDMI audio output. This approach can also be used to disable audio over HDMI for specific displays only, by matching for specific nodes using something like `node.nick`, as this can change depending on the plugged-in device.

### Setting node priority

To change which sink or source is automatically selected, you need to set its and `priority.session` values:

`/etc/wireplumber/wireplumber.conf.d/set-priorities.conf`
```
monitor.alsa.rules = [
  {
    matches = [
      {
        node.name = "alsa_output.usb-Generic_USB_Audio-00.HiFi__Speaker__sink"
      }
    ]
    actions = {
      update-props = {
        priority.session = 100
      }
    }
  }
]
```

This example sets the priority of the speaker output sink of the on-board audio on the Asus B650E-F motherboard to 100, lowered from the original value of 1000. Consequently, the other output sinks, such as the S/PDIF output of the onboard audio device or the plugged in headphones, will be selected by default due to their higher priorities, instead of the analog speaker output.

Note that priorities by default have smaller effect than expected. By default, WirePlumber falls back to devices you selected before when the computer starts or when you unplug the device. To make the priorities be respected in these cases, disable remembering the selection:

`/etc/wireplumber/wireplumber.conf.d/no-restore-default.conf`
```
wireplumber.settings = {
   node.restore-default-targets = false
}
```

### Simultaneous output to multiple sinks on the same sound card

See [PipeWire/Troubleshooting#Simultaneous output to multiple sinks on the same sound card](PipeWire/Troubleshooting.md#simultaneous-output-to-multiple-sinks-on-the-same-sound-card).

### Simultaneous output to transient devices

You may wish to output sound to onboard and external devices simultaneously - even when the external devices are not always plugged in. To accomplish this we create a virtual node that will always be present, regardless of what hardware is plugged in. We then link the transient hardware (in this example USB headphones) to the virtual node whenever they are plugged in.

First, create a script to run during login; this is usually easiest to do via your window manager's Startup function.

`/usr/local/bin/create-virtual-sink.sh`
```
#!/bin/bash

# Create a new sink called Simultaneous Output
pw-cli create-node adapter '{ factory.name=support.null-audio-sink node.name="Simultaneous Output" node.description="Simultaneous Output" media.class=Audio/Sink object.linger=true audio.position=[FL FR] }'

# Connect the normal permanent sound card output to the new sink
pw-link "Simultaneous Output:monitor_FL" alsa_output.pci-0000_05_04.0.analog-stereo:playback_FL
pw-link "Simultaneous Output:monitor_FR" alsa_output.pci-0000_05_04.0.analog-stereo:playback_FR

# Switch the default output to the new virtual sink
wpctl set-default `wpctl status | grep "\. Simultaneous Output" | egrep '^ │( )*[0-9]*' -o | cut -c6-55 | egrep -o '[0-9]*'`
```

In the above example, initially the only output device is our 'normal' on-board soundcard (alsa_output.pci-0000_05_04.0.analog-stereo). You can find the designator for your card by running `wpctl status` and `wpctl inspect`.

Run the following script when your USB headphones are inserted in order to link them to the virtual sink:

`link-virtual-sink-headphones.sh`
```
#!/bin/bash
# link the virtual sync to your headphones should run when detected by UDEV

# wait a second for the drivers to load
sleep 1s

# link the headphones to your virtual sink
sudo -u user1 env XDG_RUNTIME_DIR=/run/user/1000 pw-link "Simultaneous Output:monitor_FL" alsa_output.usb-Kingston_HyperX_Cloud_Flight_S_000000000001-00.analog-stereo:playback_FL
sudo -u user1 env XDG_RUNTIME_DIR=/run/user/1000 pw-link "Simultaneous Output:monitor_FR" alsa_output.usb-Kingston_HyperX_Cloud_Flight_S_000000000001-00.analog-stereo:playback_FR

# finish and return the code for success
exit 0
```

Ideally you would run this script automatically when your headphones are inserted. The instructions on the [udev](Udev.md) page describe how you would create a custom rule for that. (Although note that you cannot run this script directly - because udev will not load drivers until *after* any specified script has run. So you will have to have an intermediate script with some nohup trickery or something like that). You will also need to modify the above script so that the XDG_RUNTIME_DIR matches your user id number and **user1** will need to be replaced with your username.

You can add any arbitrary number of devices to this virtual sink in the same manner.

If you are having trouble keeping track what devices are connected where, the [qpwgraph](https://archlinux.org/packages/?name=qpwgraph) tool is excellent for getting a visual representation of which devices are connected to each other.

## Tips and tricks

### Delete corrupt settings

If the settings of WirePlumber are corrupted it is possible to delete all user settings. [Stop](Help/Reading.md#control-of-systemd-units) the `wireplumber.service` [user unit](Systemd/User.md), delete the settings with:

```
$ rm -r ~/.local/state/wireplumber
```

Then, you can [start](Help/Reading.md#control-of-systemd-units) the `wireplumber.service` [user unit](Systemd/User.md) back.

### Keyboard volume control

See [Keyboard shortcuts#Xorg](Keyboard_shortcuts.md#xorg) to bind the following commands to your volume keys: `XF86AudioRaiseVolume`, `XF86AudioLowerVolume`, `XF86AudioMute` and `XF86AudioMicMute`.

To raise the volume, with a limit of 150%:

```
$ wpctl set-volume -l 1.5 @DEFAULT_AUDIO_SINK@ 5%+
```

To lower the volume:

```
$ wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-
```

To mute/unmute the volume:

```
$ wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle
```

To mute/unmute the microphone:

```
$ wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle
```

> **Tip:** To use sinks or sources other than the default ones, run `wpctl status` to list all available sinks, and use sink or source numbers in place of `@DEFAULT_AUDIO_SINK@` or `_SOURCE@`.

### Show volume level

To get the volume level and mute status of the default sink:

`$ wpctl get-volume @DEFAULT_AUDIO_SINK@`
```
Volume: 0.45
```

> **Note:** The mute status is only visible when the sink is muted.

### Disable Bluetooth profile auto-switching

See [PipeWire#Automatic profile selection](PipeWire.md#automatic-profile-selection).

### Keep Bluetooth running after logout / Headless Bluetooth

> **Note:** You also need to enable [lingering](Systemd/User.md#automatic-start-up-of-systemd-user-instances) for the user running [PipeWire](PipeWire.md)/Wireplumber.

Since 0.4.8 the requirement to `support.logind` has to be disabled for the bluez seat-monitoring.

`~/.config/wireplumber/wireplumber.conf.d/disable-logind.conf`
```
wireplumber.profiles = {
  main = {
    monitor.bluez.seat-monitoring = disabled
  }
}
```

### Disable audio stack integration

If you do not want [PipeWire](PipeWire.md)/Wireplumber to take over control of your audio devices because you are opting for a different audio solution (e.g. [PulseAudio](PulseAudio.md)/[JACK](JACK_Audio_Connection_Kit.md)/[ALSA](Advanced_Linux_Sound_Architecture.md)) but still want it to be available for screen sharing/video purposes you can make use of the `wireplumber@.service` [template unit](Systemd.md#using-units) to enable a different set of default profiles. Wireplumber ships with a profile configuration that enables only the video parts and disables audio integration (including Bluetooth audio) by enabling the `video-only` template [user unit](Systemd/User.md).

[Disable](Help/Reading.md#control-of-systemd-units) `wireplumber.service` [user unit](Systemd/User.md) and [enable](Help/Reading.md#control-of-systemd-units) `wireplumber@video-only.service` user unit.

### Adjust volume for applications not currently playing audio

Some applications (e.g. launchers) play sound too briefly to adjust their volume using GUI mixers. WirePlumber stores per-application and per-node volume and mute states in a text file at `$HOME/.local/state/wireplumber/stream-properties`. This file can be edited manually to change these settings. Ensure WirePlumber is *not* running while editing, or it may overwrite the changes.

## Troubleshooting

Since WirePlumber only exists to manage PipeWire sessions, WirePlumber-related fixes may be found in [PipeWire/Troubleshooting](PipeWire/Troubleshooting.md).

## See also

- [Documentation](https://pipewire.pages.freedesktop.org/wireplumber/) — Official documentation
- [WirePlumber, the PipeWire session manager](https://www.collabora.com/news-and-blog/blog/2020/05/07/wireplumber-the-pipewire-session-manager/) — Blog post by George Kiagiadakis (Collabora) from May 2020, detailing how WirePlumber works
