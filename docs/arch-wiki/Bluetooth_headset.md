---
title: "Bluetooth headset"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bluetooth_headset"
license: "GFDL-1.3-or-later"
categories: ["Sound", "Bluetooth"]
revision: 887463
updated: "2026-10-10"
---

# Bluetooth headset

**Related articles**

- [Bluetooth](Bluetooth.md)

There are three Bluetooth audio systems (profiles bluetooth):

- A2DP (advanced audio distribution) provides music-grade stereo output (sink), typically without input (source).
  - A2DP can use a variety of codecs. The standard SBC has a poor quality-bitrate tradeoff, but much better, open-source alternatives (LDAC, AptX) have become widespread.
  - AVRCP is used on top of A2DP to provide playback control.
- HFP/HSP (hands-free/headset) provides voice-grade mono output and input. HFP builds on top of HSP.
- LE Audio is a low-energy audio standard announced in 2020. The standard codec is LC3.

The [kernel](Kernel.md), BlueZ 5, and [PipeWire](PipeWire.md) support all three profiles. Older sound servers such as [PulseAudio](PulseAudio.md) and [ALSA](Advanced_Linux_Sound_Architecture.md) only support A2DP and HFP/HSP. Although Bluetooth is infamous for being unreliable [\[1\]](https://xkcd.com/2055/), many implementations have seen massive improvements, making it a somewhat less excruciating experience on well-established hardware like Intel Bluetooth chips.

## Headset via PipeWire

[PipeWire](PipeWire.md) acts as a drop-in replacement for [PulseAudio](PulseAudio.md) and offers an easy way to set up Bluetooth headsets. It includes out-of-the-box support for A2DP sink profiles using SBC/SBC-XQ, AptX, LDAC or AAC codecs, and HFP/HSP.

[Install](Help/Reading.md#installation-of-packages) [pipewire-pulse](https://archlinux.org/packages/?name=pipewire-pulse) (which replaces [pulseaudio](https://archlinux.org/packages/?name=pulseaudio) and [pulseaudio-bluetooth](https://archlinux.org/packages/?name=pulseaudio-bluetooth)).

The daemon will be started automatically as a [user service](Systemd/User.md). Use [pavucontrol](https://archlinux.org/packages/?name=pavucontrol) or your desktop environment's settings for configuration. For more information, see [PipeWire#Bluetooth devices](PipeWire.md#bluetooth-devices).

> **Note:** You might need to [restart](Help/Reading.md#control-of-systemd-units) `bluetooth.service` and `wireplumber.service` before you can establish a connection with your headset device.

> **Note:** As of February 2025, the LE audio system is still experimental and therefore the LC3 codec is disabled by default, but with some effort it could be used. See the PipeWire wiki [\[2\]](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/LE-Audio-+-LC3-support) for updates. Alternatively, monitor this thread [\[3\]](https://gitlab.freedesktop.org/pipewire/pipewire/-/issues/1211#note_1985403).

### Troubleshooting

> **This article or section is a candidate for merging with [PipeWire#Troubleshooting](PipeWire.md).** **Notes:** The section on this page just links to [Pipewire](PipeWire.md) which has its own troubleshooting section. (Discuss in [Talk:Bluetooth headset](https://wiki.archlinux.org/title/Talk:Bluetooth_headset))

#### High audio volume due to synchronization between headphones and PipeWire

Since [version 0.3.26](https://gitlab.freedesktop.org/pipewire/pipewire/-/releases/0.3.26), PipeWire uses "hardware volume" to link the volume of the headphones with the system, making it impossible to change one without the other. On some devices, this may result in the lowest possible volume being uncomfortably loud, and volume controls becoming too coarse. Hardware volume can be disabled using either WirePlumber or Pipewire Media Session.

##### Using WirePlumber

If it does not exist, create the directory and file `/etc/wireplumber/wireplumber.conf.d/80-bluez-properties.conf` to disable hardware volume system-wide, or `~/.config/wireplumber/wireplumber.conf.d/80-bluez-properties.conf` to disable it only for your user. Edit the file to contain the following:

```
monitor.bluez.properties = {
  bluez5.enable-hw-volume = false
}
```

If you want to disable hardware volume for a specific device, add the following rule:

```
monitor.bluez.rules = [
  {
    matches = [
      {
        device.name = "~bluez_card.XX_XX_XX_XX_XX_XX"
      }
    ]
    actions = {
      update-props = {
        bluez5.hw-volume = []
      }
    }
  }
]
```

Reboot the system or restart the PipeWire and WirePlumber services for the changes to take effect.

##### Using Pipewire Media Session

If it does not exist, create the directory `/etc/pipewire/media-session.d/` to disable hardware volume system-wide, or `~/.config/pipewire/media-session.d/` to disable it only for your user. Then, copy `/usr/share/pipewire/media-session.d/bluez-monitor.conf` to the directory you created. Edit the file, and add the line

```
bluez5.enable-hw-volume = false
```

Reboot the system or the PipeWire services for the changes to take effect.

#### A2DP device connects and streams but stays silent

Some A2DP sink devices—typically DAPs and speakers in Bluetooth receiver mode (e.g. the Shanling M0 Pro)—keep their DAC muted until the source reports the AVRCP playback status "Playing". BlueZ only reports a meaningful playback status when a media player is registered with it; with none registered it always answers "Stopped", so the device accepts an otherwise perfect A2DP stream and stays silent, with no errors visible anywhere in the stack.

The symptom can be confirmed with *btmon* from [bluez-utils](https://archlinux.org/packages/?name=bluez-utils): the device registers an `EVENT_PLAYBACK_STATUS_CHANGED` notification, the host answers `Interim ... PlayStatus: 0x00 (STOPPED)` and never sends a `CHANGED` notification (indicating the playback status as `PLAYING`) while audio is streaming.

A dummy AVRCP media player registered to WirePlumber can help:

`~/.config/wireplumber/wireplumber.conf.d/60-bluez-dummy-avrcp.conf`
```
monitor.bluez.properties = {
  bluez5.dummy-avrcp-player = true
}
```

Then [restart](Help/Reading.md#control-of-systemd-units) the `wireplumber.service` [user unit](Systemd/User.md) and reconnect the device. Alternatively, running an [MPRIS](MPRIS.md) capable media player together with `mpris-proxy` from *bluez-utils* achieves the same, since BlueZ then reports that player's actual playback status.

## Headset via Bluez5/PulseAudio

> **This article or section is a candidate for merging with [Bluetooth](Bluetooth.md).** **Notes:** Significant redundancy with general setup on Bluetooth page. Should be merged there. Headset-specific info would stay on this page. (Discuss in [Talk:Bluetooth#Merging general setup from Keyboard, Mouse, Headset pages](https://wiki.archlinux.org/title/Talk:Bluetooth#Merging_general_setup_from_Keyboard,_Mouse,_Headset_pages))

[Install](Help/Reading.md#installation-of-packages) the [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa), [pulseaudio-bluetooth](https://archlinux.org/packages/?name=pulseaudio-bluetooth) and [bluez-utils](https://archlinux.org/packages/?name=bluez-utils) packages, the last of which provides the `bluetoothctl` utility.

> **Note:** Before continuing, ensure that the bluetooth device is not blocked by [rfkill](Network_configuration/Wireless/tips-and-tricks.md#rfkill-caveat).

### Configuration via CLI

[Start](Help/Reading.md#control-of-systemd-units) `bluetooth.service`.

Now we can use the *bluetoothctl* command line utility to pair and connect. For troubleshooting and more detailed explanations of *bluetoothctl* see the [Bluetooth](Bluetooth.md) article. Run

```
$ bluetoothctl
```

to be greeted by its internal command prompt. Then enter:

```
[bluetooth]# power on
[bluetooth]# agent on
[bluetooth]# default-agent
[bluetooth]# scan on
```

Now make sure that your headset is in pairing mode. It should be discovered shortly. For example,

```
[NEW] Device 00:1D:43:6D:03:26 Lasmex LBT10
```

shows a device that calls itself *"Lasmex LBT10"* and has MAC address *"00:1D:43:6D:03:26"*. We will now use that MAC address to initiate the pairing:

```
[bluetooth]# pair 00:1D:43:6D:03:26
```

After pairing, you also need to explicitly connect the device (if this does not work, try the `trust` command below *before* attempting to connect):

```
[bluetooth]# connect 00:1D:43:6D:03:26
```

If you are getting a connection error `org.bluez.Error.Failed` retry by killing existing PulseAudio daemon first:

```
$ pulseaudio -k
[bluetooth]# connect 00:1D:43:6D:03:26
```

Finally, if you want to automatically connect to this device in the future:

```
[bluetooth]# trust 00:1D:43:6D:03:26
```

If everything works correctly, you now have a separate output device in [PulseAudio](PulseAudio.md).

> **Note:** The device may be off by default. Select its audio profile (`OFF`, `A2DP`, `HFP`) in the "Configuration" tab of [pavucontrol](https://archlinux.org/packages/?name=pavucontrol).

You can now redirect any audio through that device using the "Playback" and "Recording" tabs of [pavucontrol](https://archlinux.org/packages/?name=pavucontrol).

You can now disable scanning again and exit the program:

```
[bluetooth]# scan off
[bluetooth]# exit
```

#### Setting up auto connection

To make your headset auto connect you need to enable PulseAudio's switch-on-connect module. Do this by adding the following lines to `/etc/pulse/default.pa`:

`/etc/pulse/default.pa`
```
### Automatically switch to newly-connected devices
load-module module-switch-on-connect
```

> **Note:** Make sure that your bluetooth audio device is *trusted*, otherwise repeated pairing will fail. See [Bluetooth#Pairing](Bluetooth/pairing.md) for details.

### Configuration via GNOME Bluetooth

> **Note:** The A2DP profile will not be activated using this method with PulseAudio 9/10 due to an ongoing bug, leading to possible low quality mono sound. See [#A2DP not working with PulseAudio](Bluetooth_headset.md#a2dp-not-working-with-pulseaudio) for a possible solution.

You can use [GNOME Bluetooth](Bluetooth/installation.md#graphical) graphical front-end to easily configure your bluetooth headset.

First, you need to be sure that `bluetooth.service` systemd unit is running.

Open GNOME Bluetooth and activate the bluetooth. After scanning for devices, you can connect to your headset selecting it on the device list. You can directly access to sound configuration panel from the device menu. On the sound panel, a new sink should appear when your device is connected.

### LDAC/aptX

[LDAC](https://en.wikipedia.org/wiki/LDAC_%28codec%29)/[aptX](https://en.wikipedia.org/wiki/aptX) codecs are supported as of [PulseAudio 15.0](https://www.freedesktop.org/wiki/Software/PulseAudio/Notes/15.0/#supportforldacandaptxbluetoothcodecsplussbcxqsbcwithhigher-qualityparameters). You can verify the codec you are using for connection as follows:

```
$ pactl list | grep a2dp_codec
```

### Troubleshooting

> **Note:** Many users report frustration with getting A2DP/Bluetooth Headsets to work. see [#Switch between HSP/HFP and A2DP setting](Bluetooth_headset.md#switch-between-hsphfp-and-a2dp-setting) for additional information.

#### Bad sound / Static noise / "Muddy" sound

If you experience bad sound quality with your headset, it could in all likelihood be because your headset is not set to the correct profile. See [#Switch between HSP/HFP and A2DP setting](Bluetooth_headset.md#switch-between-hsphfp-and-a2dp-setting) to solve the problem.

If you suspect the bad sound quality is due to a poor bluetooth connection, you might compensate for it by switching to a lower bit-rate and lower audio quality codec such as SBC or aptX using `pactl`:

```
$ pactl send-message /card/bluez_card.XX_XX_XX_XX_XX_XX/bluez switch-codec '"sbc"'
```

where a list of available codecs can be obtained by:

```
$ pactl send-message /card/bluez_card.XX_XX_XX_XX_XX_XX/bluez list-codecs
```

#### Selected audio profile, but headset inactive and audio cannot be redirected

Deceptively, this menu is available before the device has been connected; annoyingly it will have no effect. The menu seems to be created as soon as the receiver recognizes the device.

Make sure to run `bluetoothctl` as root and connect the device manually. There may be configuration options to remove the need to do this each time, but neither pairing nor trusting induce automatic connecting for me.

#### Pairing fails with AuthenticationFailed

If pairing fails, you can try enabling or [disabling SSPMode](https://stackoverflow.com/questions/12888589/linux-command-line-howto-accept-pairing-for-bluetooth-device-without-pin) with:

```
# btmgmt ssp off
```

or

```
# btmgmt ssp on
```

You may need to turn off Bluetooth while you run this command.

#### Pairing works, but connecting does not

You might see the following error in *bluetoothctl*:

```
[bluetooth]# connect 00:1D:43:6D:03:26
Attempting to connect to 00:1D:43:6D:03:26
Failed to connect: org.bluez.Error.Failed
```

To further investigate, check the [unit status](Help/Reading.md#control-of-systemd-units) of `bluetooth.service` or have a look at the log as follows:

```
# journalctl -n 20
```

You might see a message like this:

```
bluetoothd[5556]: a2dp-sink profile connect failed for 00:1D:43:6D:03:26: Protocol not available
```

This may be due to the [pulseaudio-bluetooth](https://archlinux.org/packages/?name=pulseaudio-bluetooth) package not being installed. Install it if it is missing, then restart PulseAudio.

It can also be due to permission, especially if starting PulseAudio as root allows you to connect. See `/usr/share/dbus-1/system.d/bluetooth.conf` for reference.

If the issue is not due to the missing package, the problem in this case is that PulseAudio is not catching up. A common solution to this problem is to restart PulseAudio. Note that it is perfectly fine to run *bluetoothctl* as root while PulseAudio runs as user. After restarting PulseAudio, retry to connect. It is not necessary to repeat the pairing.

If restarting PulseAudio does not work, you need to load module-bluetooth-discover.

```
# pactl load-module module-bluetooth-discover
```

The same load-module command can be added to `/etc/pulse/default.pa`.

If that still does not work, or you are using PulseAudio system-wide mode, also load the following PulseAudio modules (again these can be loaded via your `default.pa` or `system.pa`):

```
module-bluetooth-policy
module-bluez5-device
module-bluez5-discover
```

It is also possible there are no write [permissions](File_permissions_and_attributes.md) for the owner of `/var/lib/bluetooth/`. If this is the case, you may get the device to work by removing and re-pairing it, but the issue will return after rebooting. Restoring write permissions fixes this issue:

```
# chmod -R u+w /var/lib/bluetooth
```

#### Connecting works, but there are sound glitches all the time

This is very likely to occur when the Bluetooth and the Wi-Fi share the same chip as they share the same physical antenna and possibly band range (2.4GHz). Although this works seamlessly on Windows, this is not the case on Linux.

A possible solution is to move your Wi-Fi network to 5GHz so that there will be no interference. If your card/router does not support this, you can upgrade your Wi-Fi drivers/firmware.

If nothing of the previous is possible, a less effective mitigation is to tweak the fragment size and the latency on PulseAudio output port, trying to compensate interference. Reasonable values must be chosen, because these settings can make the audio out of sync (e.g. when playing videos). To change the latency of the bluetooth headset's port (e.g. to 125000 microseconds in the following example):

```
$ pactl set-port-latency-offset <bluez_card> headset-output 125000
```

where the identifier of the card can be found with

```
$ pacmd list-sinks | grep -Eo 'bluez_card[^>]*'
```

The fragment size can be set in `/etc/pulse/daemon.conf` and takes effect after a restart of PulseAudio (for more details please see [PulseAudio/Troubleshooting#Setting the default fragment number and buffer size in PulseAudio](PulseAudio/Troubleshooting.md#setting-the-default-fragment-number-and-buffer-size-in-pulseaudio)).

Perhaps it will help to add `options ath9k btcoex_enable=1` to the `/etc/modprobe.d/ath9k.conf` (with the appropriate bluetooth adapter):

`/etc/modprobe.d/ath9k.conf`
```
# possibly fix for sound glitches
options ath9k btcoex_enable=1
```

Then restart.

> **This article or section needs expansion.** **Reason:** Missing citation(s) for the mentioned reports. (Discuss in [Talk:Bluetooth headset](https://wiki.archlinux.org/title/Talk:Bluetooth_headset))

Severe stuttering has also been reported on certain bluetooth adapters when bluetooth scanning is on, and several devices are broadcasting their presence.

To confirm, disable bluetooth scanning:

```
$ bluetoothctl
[bluetooth]# scan off
[bluetooth]# exit
```

Ensure no other bluetooth manager such as `blueman-manager` is overriding this. For instance, if the "search" function is triggered.

#### Connecting works, but there is no sound

Make sure that you see the following messages in your [journal](Systemd/Journal.md):

```
bluetoothd[5556]: Endpoint registered: sender=:1.83 path=/MediaEndpoint/A2DPSource
bluetoothd[5556]: Endpoint registered: sender=:1.83 path=/MediaEndpoint/A2DPSink
```

If you see a message similar to this, you can go on and investigate your PulseAudio configuration. Otherwise, go back and ensure the connection is successful.

> **This article or section is a candidate for merging with [PulseAudio/Troubleshooting](PulseAudio/Troubleshooting.md).** **Notes:** The following seems to be general issue: [\[4\]](https://wiki.archlinux.org/index.php?title=PulseAudio/Troubleshooting&diff=next&oldid=421986) (Discuss in [Talk:Bluetooth headset](https://wiki.archlinux.org/title/Talk:Bluetooth_headset))

When using [GDM](GDM.md), another instance of PulseAudio is started, which "captures" your bluetooth device connection. This can be prevented by [masking](Help/Reading.md#control-of-systemd-units) the PulseAudio socket for the GDM user by doing the following:

```
# mkdir -p  /var/lib/gdm/.config/systemd/user
# ln -s /dev/null  /var/lib/gdm/.config/systemd/user/pulseaudio.socket
```

On next reboot the second instance of PulseAudio will not be started.

It may happen that bluez wrongly considers a headset as not a2dp capable. In this case, search the index of the bluetooth device with

```
$ pacmd ls
```

Among the output there should be a section related to the bluetooth headset, containing something similar to

`$ pacmd ls`
```
index: 2
        name: <bluez_card.XX_XX_XX_XX_XX_XX>
        driver: <module-bluez5-device.c>
        owner module: 27
        properties:
                device.description = "SONY MDR-100ABN"
                device.string = "XX:XX:XX:XX:XX:XX"
                device.api = "bluez"
                device.class = "sound"
                ...
```

To manually set the profile, run

```
$ pacmd set-card-profile 2 a2dp_sink
```

where 2 is the index of the device retrieved through `pacmd ls`.

#### Connecting works, but the device does not show up in PulseAudio sinks

If the headphones connect successfully (which can be [confirmed](Bluetooth/pairing.md) via `bluetoothctl`) but do not show up as an output/input sink in `pavucontrol`, you can try adding (or creating) the following policy to your Bluetooth configuration file `/etc/bluetooth/audio.conf`:

`/etc/bluetooth/audio.conf`
```
[General]
Enable=Control,Gateway,Headset,Media,Sink,Socket,Source
```

[Restart](Help/Reading.md#control-of-systemd-units) the `bluetooth.service`, then reconnect the headphones.

Some users [report](https://bbs.archlinux.org/viewtopic.php?id=234790) that this has solved their problem.

#### Connecting works, sound plays fine until headphones become idle, then stutters

If the headphones play sound correctly until they become idle and then stutter on resume (e.g. because the sound is paused, or because no sound is played for a while), try disabling PulseAudio's automatic sink/source suspension on idle.

Some user [reports](https://bbs.archlinux.org/viewtopic.php?id=117420) huge delays or even no sound when the Bluetooth connection does not send any data. This is due to the `module-suspend-on-idle` module, which automatically suspends sinks/sources on idle. As this can cause problems with headset, the responsible module can be deactivated.

To disable loading of the `module-suspend-on-idle` module, comment out the following line in the configuration file in use (`~/.config/pulse/default.pa` or `/etc/pulse/default.pa`):

`~/.config/pulse/default.pa`
```
### Automatically suspend sinks/sources that become idle for too long
#load-module module-suspend-on-idle
```

Finally restart PulseAudio to apply the changes.

#### UUIDs has unsupported type

During pairing you might see this output in *bluetoothctl*:

```
[CHG] Device 00:1D:43:6D:03:26 UUIDs has unsupported type
```

This message is a very common one and can be ignored.

#### PC shows device as paired, but is not recognized by device

This may be due to the device not supporting Bluetooth LE for pairing, but it attempts to connect in LE mode by default. Most likely error: `Failed to connect: org.bluez.Error.Failed br-connection-key-missing`

Try setting `ControllerMode = bredr` in `/etc/bluetooth/main.conf`. See [\[5\]](https://unix.stackexchange.com/questions/292189/pairing-bose-qc-35-over-bluetooth-on-fedora).

#### Device connects, then disconnects after a few moments

If you see messages like the following in the [journal](Systemd/Journal.md), and your device fails to connect or disconnects shortly after connecting:

```
bluetoothd: Unable to get connect data for Headset Voice gateway: getpeername: Transport endpoint is not connected (107)
bluetoothd: connect error: Connection refused (111)
```

This may be because you have already paired the device with another operating system using the same bluetooth adapter (e.g., dual-booting). Some devices cannot handle multiple pairings associated with the same MAC address (i.e., bluetooth adapter). You can fix this by re-pairing the device. Start by removing the device:

```
$ bluetoothctl
[bluetooth]# devices
Device XX:XX:XX:XX:XX:XX My Device
[bluetooth]# remove XX:XX:XX:XX:XX:XX
```

Then [restart](Help/Reading.md#control-of-systemd-units) `bluetooth.service`, turn on your bluetooth adapter, make your device discoverable, re-scan for devices, and re-pair your device. Depending on your bluetooth manager, you may need to perform a full reboot in order to re-discover the device.

#### Apple AirPods have low volume

Create a [drop-in file](Systemd.md#drop-in-files) for `bluetooth.service` with the following contents:

`/etc/systemd/system/bluetooth.service.d/noplugin-avrc.conf`
```
[Service]
ExecStart=
ExecStart=/usr/lib/bluetooth/bluetoothd --noplugin=avrcp
```

Then, [restart](Help/Reading.md#control-of-systemd-units) `bluetooth.service`, [reload](Help/Reading.md#control-of-systemd-units) its configuration, and reconnect your headset.

This can also solve issues with some devices that are unable to be controlled through AVRCP.

#### Apple AirPods Pro working with PulseAudio as A2DP Sink but not with HSP/HFP

If you find that AirPods Pro are working with PulseAudio, but are incapable of using the HSP/HFP configurations (in *pavucontrol*'s *Configurations* tab, usually listed as unavailable), try switching to [pipewire-pulse](https://archlinux.org/packages/?name=pipewire-pulse).

Note that switching to *pipewire-pulse* (and restarting your computer or the appropriate user-level *systemd* services) should enable HSP/HFP, but may also disable A2DP. (When selecting *A2DP Sink* in the *Configurations* tab, the option is instantly deselected and becomes *Off*.) If you encounter this issue, try removing/renaming the `/var/lib/bluetooth` folder like so:

```
# mv /var/lib/bluetooth /var/lib/bluetooth.bak
```

Re-pair your AirPods Pro (and other devices) afterwards. This should make all configurations (HSP/HFP and A2DP) available again and easily accessible from *pavucontrol* and *pacmd*.

#### HSP problem: the bluetooth sink and source are created, but no audio is being transmitted

You may be missing firmware or the SCO (audio protocol of HSP and HFP) routing might be wrong. See [the PulseAudio documentation on this matter](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Bluetooth/#index10h3) - firmware for Broadcom chips can be installed with [broadcom-bt-firmware](https://aur.archlinux.org/packages/broadcom-bt-firmware/) (AUR).

#### Error: Failed to start discovery org.bluez.Error.InProgress

On old Bluetooth versions like 4.0, if your headset is discovered, but fails to connect with the error `Failed to start discovery org.bluez.Error.InProgress`, install [bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools) and run

```
$ hciconfig hciX up
$ hciconfig hciX reset
```

where *X* is the identifier of your computer's bluetooth device (typically 0).

You should then be able to connect following the steps in [#Configuration via CLI](Bluetooth_headset.md#configuration-via-cli).

Headsets using BT 4.1 and later should reset fine via the `power off` and `power on` commands via `bluetoothctl`.

#### High audio volume due to synchronization between headphones and PulseAudio

As of [PulseAudio 15](https://www.freedesktop.org/wiki/Software/PulseAudio/Notes/15.0/#supportforbluetootha2dpavrcpabsolutevolume), "Absolute Volume" interlocks the audio volume of your headphones with PulseAudio, making it impossible to change one without the other. On some headphones, e.g. on the Hoco W25, this may result in irritating loudness. To disable "Absolute Volume", edit `/etc/pulse/default.pa` and change the line

```
load-module module-bluetooth-discover
```

to

```
load-module module-bluetooth-discover avrcp_absolute_volume=false
```

The same feature is present in PipeWire and can be disabled if you are using WirePlubmer. Create and populate the `bluez-monitor.conf` file as shown below:

`~/.config/wireplumber/wireplumber.conf.d/bluez-monitor.conf`
```
monitor.bluez.properties = {
    bluez5.enable-hw-volume = false
}
```

## Switch between HSP/HFP and A2DP setting

This can easily be achieved by the following command where the `card_number` can be obtained by running `pacmd list-cards`.

```
$ pacmd set-card-profile card_number a2dp_sink
```

Note that the different profiles might have different volumes and you need to increase the volume of the new profile before you hear something again.

For enabling automatic profile switching from A2DP to HSP when a recording stream appears without any role set, you can append `auto_switch=2` to `load-module module-bluetooth-policy` in `/etc/pulse/default.pa`.

For more information about PulseAudio profiles, see [PulseAudio Documentation](https://freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Bluetooth/#index1h2).

### A2DP not working with PulseAudio

#### Socket interface problem

If PulseAudio fails when changing the profile to A2DP with bluez 4.1+ and PulseAudio 3.0+, you can try disabling the Socket interface from `/etc/bluetooth/main.conf` by removing the line `Enable=Socket` and adding line `Disable=Socket`.

#### A2DP sink profile is unavailable

When the A2DP sink profile is unavailable it will not be possible to switch to the A2DP sink (output) with a PulseAudio front-end and the A2DP sink will not even be listed. This can be confirmed with `pactl`.

```
$ pactl list | grep -C2 A2DP
     Profiles:
             headset_head_unit: Headset Head Unit (HSP/HFP) (sinks: 1, sources: 1, priority: 30, available: yes)
             a2dp_sink: High Fidelity Playback (A2DP Sink) (sinks: 1, sources: 0, priority: 40, available: no)
             off: Off (sinks: 0, sources: 0, priority: 0, available: yes)
        Active Profile: headset_head_unit
```

Trying to manually set the card profile with `pacmd` will fail.

```
$ pacmd set-card-profile bluez_card.C4_45_67_09_12_00 a2dp_sink
Failed to set card profile to 'a2dp_sink'.
```

This is known to happen from version 10.0 of PulseAudio when connecting to Bluetooth headphones via Bluedevil or another BlueZ front-end. See [related bug report.](https://gitlab.freedesktop.org/pulseaudio/pulseaudio/issues/525)

This issue also appears after initial pairing of Headphones with some Bluetooth controllers (e.g. `0a12:0001, Cambridge Silicon Radio`) which might default to the `Handsfree` or `Headset - HS` service and will not allow switching to the A2DP PulseAudio sink that requires the `AudioSink` service.

Possible solutions:

- For some headsets, using the headset's volume or play/pause controls while connected can trigger the A2DP profile to become available.
- Try starting with the normal linux or linux-lts kernel if you are using something else.
- It is possible that connecting to a headset via `bluetoothctl` from [bluez-utils](https://archlinux.org/packages/?name=bluez-utils) will make the A2DP sink profile available. There is an automation for this every time a bluetooth device is connected: [fix-bt-a2dp](https://aur.archlinux.org/packages/fix-bt-a2dp/) (AUR) ([detailed usage](https://github.com/pastleo/fix-bt-a2dp#usage))

```
[bluetooth]# connect headset_MAC_address
```

- Manually switching to Bluetooth's `AudioSink` service which would make the A2DP profile and its A2DP PulseAudio sink available. This can be done with blueman-manager which included in [blueman](https://archlinux.org/packages/?name=blueman) or by registering the UUID of the AudioSink service with `bluetoothctl`.

```
$ bluetoothctl
[bluetooth]# menu gatt
[bluetooth]# register-service 0000110b-0000-1000-8000-00805f9b34fb
[bluetooth]# quit
```

- Disable the headset profile

`/etc/bluetooth/main.conf`
```
[General]
Disable=Headset
```

- Enable MultiProfile support. This may help with headsets that support A2DP as well as Headset audio.

`/etc/bluetooth/main.conf`
```
[General]
MultiProfile=multiple
```

- Sometimes, none of the steps above will work. You may have tried rebooting and powering bluetooth off and on to no avail. In this case, try [restarting](Help/Reading.md#control-of-systemd-units) the `bluetooth.service`.
- For some headphone models with audio control panel, the A2DP profile must be enabled by pressing the *Play/Pause* button on the panel.

#### Gnome with GDM

The instructions below were tested on Gnome 3.24.2 and PulseAudio 10.0 however they may still be applicable and useful for other versions.

If PulseAudio fails when changing the profile to A2DP while using GNOME with GDM, you need to prevent GDM from starting its own instance of PulseAudio:

- Prevent PulseAudio clients from automatically starting a server if one is not running by adding the following:

`/var/lib/gdm/.config/pulse/client.conf`
```
autospawn = no
daemon-binary = /bin/true
```

- Prevent systemd from starting PulseAudio anyway with socket activation:

```
$ sudo -ugdm mkdir -p /var/lib/gdm/.config/systemd/user
$ sudo -ugdm ln -s /dev/null /var/lib/gdm/.config/systemd/user/pulseaudio.socket
```

- Restart, and check that there is no PulseAudio process for the `gdm` user using:

```
$ pgrep -u gdm pulseaudio
```

Further discussion about this problem and alternative fixes can be found at [\[6\]](https://bbs.archlinux.org/viewtopic.php?id=194006) and [\[7\]](https://bbs.archlinux.org/viewtopic.php?id=196689). Alternatively, one may try and install [fix-bt-a2dp](https://aur.archlinux.org/packages/fix-bt-a2dp/) (AUR).

### HFP not working with PulseAudio

> **Note:** Some users have reported success in enabling HFP support by replacing PulseAudio with PipeWire for Bluetooth support. [\[8\]](https://www.reddit.com/r/archlinux/comments/w69mij/hfp_audio_is_no_longer_available_stuck_on/) See [#Headset via PipeWire](Bluetooth_headset.md#headset-via-pipewire) for installation instructions.

HFP-only bluetooth headsets may not be usable in the standard configuration of PulseAudio. The respective profiles occur, but they are not available:

`bluetoothctl info`
```
UUID: Audio Sink                (0000110b-0000-1000-8000-00805f9b34fb)
UUID: A/V Remote Control Target (0000110c-0000-1000-8000-00805f9b34fb)
UUID: A/V Remote Control        (0000110e-0000-1000-8000-00805f9b34fb)
UUID: Handsfree                 (0000111e-0000-1000-8000-00805f9b34fb)
```

`pactl list`
```
...
Profiles:
      ...
      headset_head_unit: Headset Head Unit (HSP/HFP) (sinks: 1, sources: 1, priority: 30, available: no)
```

To solve the respective issue, update PulseAudio and BlueZ to latest versions. Then [install](Help/Reading.md#installation-of-packages) [ofono](https://aur.archlinux.org/packages/ofono/) (AUR) and [phonesim](https://aur.archlinux.org/packages/phonesim/) (AUR) then create / activate a fake modem as described here [\[9\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Bluetooth/#index1h3):

> **Note:** The steps following the creation of `phonesim.conf` should be done *every time* you want to connect the headset.

- Create `/etc/ofono/phonesim.conf` with:

```
[phonesim]
Address=127.0.0.1
Driver=phonesim
Port=12345
```

- Start as user:

```
$ phonesim -p 12345 /usr/share/phonesim/default.xml &
```

- [Enable/start](Help/Reading.md#control-of-systemd-units) the `ofono.service`.
- Power modem:

```
$ dbus-send --print-reply --system --dest=org.ofono /phonesim org.ofono.Modem.SetProperty string:"Powered" variant:boolean:true
```

- Activate modem:

```
$ dbus-send --print-reply --system --dest=org.ofono /phonesim org.ofono.Modem.SetProperty string:"Online" variant:boolean:true
```

- To check the results, use the test commands from [ofono](https://aur.archlinux.org/packages/ofono/) (AUR) installed in `/usr/lib/ofono/test/`. To power, activate, and test the modem you can use:

```
$ /usr/lib/ofono/test/enable-modem /phonesim
$ /usr/lib/ofono/test/online-modem /phonesim
$ /usr/lib/ofono/test/list-modems
```

The output of the respective modem section should be like this:

```
...
[ /phonesim ]
  Online = 1
  Powered = 1
  Lockdown = 0
  Emergency = 0
  Manufacturer = MeeGo
  ...
```

- Finally, restart PulseAudio and reconnect headset. Now, HFP should be available:

```
headset_head_unit: Headset Head Unit (HSP/HFP) (sinks: 1, sources: 1, priority: 30, available: yes)
```

> **Note:** HFP support is not stable and may cause glitches with switching to A2DP; try reconnecting, if the needed mode is not available.

### Disable PulseAudio auto switching headset to HSP/HFP

When using a bluetooth headset that supports multiple profiles, some applications switch to HSP/HFP profile automatically. If this behaviour is undesired you can disable this by appending the auto_switch=false parameter to the bluetooth-policy module:

`/etc/pulse/default.pa`
```
load-module module-bluetooth-policy auto_switch=false
```

### Disable WirePlumber auto-switching

WirePlumber has profile auto-switching enabled by default. It can automatically switch between HSP/HFP and A2DP profiles whenever an input stream is detected. You can disable it with the following command:

```
$ wpctl settings --save bluetooth.autoswitch-to-headset-profile false
```

### Disable PipeWire HSP/HFP profile

Unlike PulseAudio, [PipeWire does not automatically switch between A2DP and HSP/HFP](PipeWire.md#automatic-profile-selection) in response to input events. However, rather than to enable automatically switching to the (lower audio quality) HSP/HFP profile if A2DP fails, you may prefer to disable the former altogether. To do so, create or edit a bluez configuration as shown below.

> **Note:** HSP mode is required for built-in microphones to work [\[10\]](https://www.reddit.com/r/pop_os/comments/otofgt/bluetooth_headphone_switches_to_hsphfp_when/).

`/etc/wireplumber/wireplumber.conf.d/51-mitigate-annoying-profile-switch.conf (or ~/.config/wireplumber/wireplumber.conf.d/51-mitigate-annoying-profile-switch.conf)`
```
## In WirePlumber there's a bug where some applications trigger switching to Headset Profile
## --
## See issue #634, #645, #630, #629, #613
## --
## This config mitigates the issue by completely disabling the switching and support for Headset Profile (HFP)
## Using this would only make sense if you never plan on using the microphone that comes with your headset.

wireplumber.settings = {
  ## Whether to use headset profile in the presence of an input stream.
  ## --
  ## Disable for now, as it causes issues. See note at the top as to why.
  bluetooth.autoswitch-to-headset-profile = false
}

monitor.bluez.properties = {
  ## Enabled roles (default: [ a2dp_sink a2dp_source bap_sink bap_source hfp_hf hfp_ag ])
  ##
  ## Currently some headsets (Sony WH-1000XM3) are not working with
  ## both hsp_ag and hfp_ag enabled, so by default we enable only HFP.
  ##
  ## Supported roles: hsp_hs (HSP Headset),
  ##                  hsp_ag (HSP Audio Gateway),
  ##                  hfp_hf (HFP Hands-Free),
  ##                  hfp_ag (HFP Audio Gateway)
  ##                  a2dp_sink (A2DP Audio Sink)
  ##                  a2dp_source (A2DP Audio Source)
  ##                  bap_sink (LE Audio Basic Audio Profile Sink)
  ##                  bap_source (LE Audio Basic Audio Profile Source)
  ## --
  ## Only enable A2DP here and disable HFP. See note at the top as to why.
  bluez5.roles = [ a2dp_sink a2dp_source ]
}
```

As suggested in [this comment on the Wireplumber issue tracker](https://gitlab.freedesktop.org/pipewire/wireplumber/-/issues/634#note_2444019).

### Alternative: A2DP duplex channel

FastStream, AptX LL, and "Opus 05 Pro" ([a pipewire invention](https://gitlab.freedesktop.org/pipewire/pipewire/-/merge_requests/1322)) have a "duplex" channel that allows for sending microphone audio back without needing to go into HSP/HFP and tolerate the sound quality degradation. PipeWire, but not PulseAudio, has support for this feature. Support is automatic upon feature detection. Interaction with existing profile switcher (WirePlumber) is unknown.

## Tips and tricks

The following applies to both PipeWire and PulseAudio.

### Battery level reporting

> **Note:** This is an experimental feature. Enabling it may prevent some Bluetooth mice from connecting automatically (see [GitHub issue](https://github.com/bluez/bluez/issues/236)).

To get the current battery level of your headset reported to [upower](https://archlinux.org/packages/?name=upower), you must enable bluez' D-Bus experimental features as described in [Bluetooth#Enabling experimental features](Bluetooth/configuration.md#enabling-experimental-features).

### Media controls

To use the media controls they may be forwarded to MPRIS, where they can be picked up by media players that support MPRIS for external control. See [MPRIS#Bluetooth](MPRIS.md#bluetooth) for details.

### AVRCP Media controls

This may be desired for bluetooth headsets with overly sensitive touch controls, and AVRCP playback controls can be disabled through the `inhibited` sysfs file corresponding to the virtual AVRCP input device, for example `/sys/devices/virtual/input/input877/inhibited`. The correct virtual input can be identified via the `name` attribute, `/sys/devices/virtual/input/input877/name`, which may for example be "Soundcore Life P3 (AVRCP)". Echoing `1` to this file inhibits/disables AVRCP, and echoing `0` re-enables it. This can be changed dynamically at runtime without restarting bluetoothd or disconnecting your device.

This will be reset on device disconnect and reconnect, so it is likely desired to automatically set it via a [udev](Udev.md) rule such as:

```
SUBSYSTEM=="input" ATTR{name}=="Soundcore Life P3 (AVRCP)" ATTR{inhibited}="1"
```

If you want to be able to change this attribute as a regular user, see [udev#Allowing regular users to use devices](Udev.md#allowing-regular-users-to-use-devices)
