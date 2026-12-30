---
title: "PulseAudio/Examples: Simultaneous output to multiple HDMI / DisplayPort outputs"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Simultaneous_output_to_multiple_HDMI_/_DisplayPort_outputs"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Simultaneous output to multiple HDMI / DisplayPort outputs

By default, PulseAudio uses only one HDMI / DisplayPort output per device. It allows you to choose an output by setting a profile, but does not allow to use multiple outputs at the same time. As a workaround, you can manually add another output as a separate PulseAudio device.

## Finding HDMI / DisplayPort output

Find the working output by listing the available cards:

`$ aplay -l`
```
**** List of PLAYBACK Hardware Devices ****
 card 0: NVidia [HDA NVidia], device 0: ALC1200 Analog [ALC1200 Analog]
   Subdevices: 1/1
   Subdevice #0: subdevice #0
 card 0: NVidia [HDA NVidia], device 3: ALC1200 Digital [ALC1200 Digital]
   Subdevices: 1/1
   Subdevice #0: subdevice #0
 card 1: NVidia_1 [HDA NVidia], device 3: HDMI 0 [HDMI 0]
   Subdevices: 1/1
   Subdevice #0: subdevice #0
 card 1: NVidia_1 [HDA NVidia], device 7: HDMI 0 [HDMI 0]
   Subdevices: 0/1
   Subdevice #0: subdevice #0
 card 1: NVidia_1 [HDA NVidia], device 8: HDMI 0 [HDMI 0]
   Subdevices: 1/1
   Subdevice #0: subdevice #0
 card 1: NVidia_1 [HDA NVidia], device 9: HDMI 0 [HDMI 0]
   Subdevices: 1/1
   Subdevice #0: subdevice #0
```

In case your HDMI / DisplayPort output is wired to the NVIDIA card, but `aplay` does not detect an NVIDIA audio card, follow [NVIDIA/Troubleshooting#No audio over HDMI](../../NVIDIA/Troubleshooting.md#no-audio-over-hdmi).

## Testing for the correct card

Now that we have a list of detected cards and devices, users will need to test for which one is outputting to the TV/monitor; for example, to test card **1**, device **3** from the list above:

```
$ aplay -D plughw:1,3 /usr/share/sounds/alsa/Front_Right.wav
```

If you get `Device or resource busy`, this probably means the device is already being used by PulseAudio; you may need to stop it temporarily.

If there is no audio, then try substituting a different card and/or device number. In this example, the TV/monitor is connected to card `1`, device `7`.

## Manually configuring PulseAudio to add the additional output

Having identified which HDMI / DisplayPort device is working, PulseAudio can be forced to use it by creating a *.pa* configuration file in `/etc/pulse/default.pa.d/`:

```
load-module module-alsa-sink device=hw:1,7
```

where the `1` is the card and the `7` is the device found to work in the previous section.

Restart PulseAudio:

```
$ pulseaudio -k
$ pulseaudio --start
```

Both outputs should now be available as separate devices (see the *Output Devices* tab in [pavucontrol](https://archlinux.org/packages/?name=pavucontrol)).

If the second device does not appear, this may be because the output you chose is already used by PulseAudio by default; change it by choosing a different profile (you can use the *Configuration* tab in *pavucontrol*), or set a different output in the configuration file you created, then restart PulseAudio.

The *Playback* tab in *pavucontrol* allows you to route applications to specific outputs.

If you want to output the same audio to both outputs, you can use `module-combine-sink` or `module-loopback` in a way similar to that described in [#Simultaneous HDMI and analog output](simultaneous-hdmi-and-analog-output.md) (but you do not need to add `load-module module-alsa-sink` because you have already added it).

## Automatically switch audio to HDMI / DisplayPort

Instead of creating an additional PulseAudio device, you can create a script to switch to the desired audio profile if an HDMI / DisplayPort cable is plugged in (adapt the names of all devices to match your system):

`/usr/local/bin/hdmi_sound_toggle.sh`
```
#!/bin/bash

export PATH=/usr/bin

USER_NAME=$(who | awk -v vt=tty$(fgconsole) '$0 ~ vt {print $1}')
USER_ID=$(id -u "$USER_NAME")
CARD_PATH="/sys/class/drm/card0/"
AUDIO_OUTPUT="analog-surround-40"
PULSE_SERVER="unix:/run/user/"$USER_ID"/pulse/native"

for OUTPUT in $(cd "$CARD_PATH" && echo card*); do
  OUT_STATUS=$(<"$CARD_PATH"/"$OUTPUT"/status)
  if [[ $OUT_STATUS == connected ]]
  then
    echo $OUTPUT connected
    case "$OUTPUT" in
      "card0-HDMI-A-1")
        AUDIO_OUTPUT="hdmi-stereo" # Digital Stereo (HDMI 1)
     ;;
      "card0-HDMI-A-2")
        AUDIO_OUTPUT="hdmi-stereo-extra1" # Digital Stereo (HDMI 2)
     ;;
    esac
  fi
done
echo selecting output $AUDIO_OUTPUT
sleep 0.2 # prevents sound issues caused by switching too fast
sudo -u "$USER_NAME" pactl --server "$PULSE_SERVER" set-card-profile 0 output:$AUDIO_OUTPUT+input:analog-stereo
```

Make the script [executable](../../Help/Reading.md#make-executable).

Create a [udev](../../Udev.md) rule to run this script when the status of the HDMI / DisplayPort change:

`/etc/udev/rules.d/99-hdmi_sound.rules`
```
KERNEL=="card0", SUBSYSTEM=="drm", ACTION=="change", RUN+="/usr/local/bin/hdmi_sound_toggle.sh"
```

To make the change effective do not forget to reload the udev rules:

```
# udevadm control --reload-rules
```

A reboot might be required.

> **Note:** The udev rule may not work if [NVIDIA#fbdev](../../NVIDIA.md#fbdev) is enabled. [\[1\]](https://forums.developer.nvidia.com/t/545-29-06-no-udev-events/278697) You can check this by running `udevadm monitor` and trying to connect or disconnect the HDMI cable. If this command does not show any events, add the `fbdev=0` [kernel module parameter](../../Kernel_module.md#setting-module-options) for the `nvidia_drm` module.
