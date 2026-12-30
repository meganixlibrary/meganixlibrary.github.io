---
title: "nvidia-xrun"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Nvidia-xrun"
license: "GFDL-1.3-or-later"
categories: ["Graphics"]
revision: 858309
updated: "2025-12-21"
---

# nvidia-xrun

[nvidia-xrun](https://github.com/Witko/nvidia-xrun) is a utility that allows NVIDIA Optimus-enabled laptops to run [X server](Xorg.md) with discrete NVIDIA graphics on demand. This solution offers full GPU utilization, compatibility and better performance than [Bumblebee](Bumblebee.md).

X server can only be used with integrated graphics or discrete NVIDIA graphics, but not both, so the user might want to switch to a separate [virtual console](Linux_console.md) and start another X server using different graphics from what was used for the first X server.

## Installation

[Install](Help/Reading.md#installation-of-packages):

- The [NVIDIA](NVIDIA.md) driver
- [nvidia-xrun-git](https://aur.archlinux.org/packages/nvidia-xrun-git/) (AUR)(recommended) or [nvidia-xrun](https://aur.archlinux.org/packages/nvidia-xrun/) (AUR) (old method, uses bumblebee to switch off the dedicated card)
- Any [window manager](Window_manager.md), since running application directly like with `nvidia-xrun application` is not recommended.

## Configuration

### Setting the right bus id

Find your display device bus id:

```
$ lspci -d 10de::03xx | awk '{print $1}'
```

It might return something similar to `01:00.0`. Then create a file (for example `/etc/X11/nvidia-xorg.conf.d/30-nvidia.conf`) to set the proper bus id:

`/etc/X11/nvidia-xorg.conf.d/30-nvidia.conf`
```
Section "Device"
    Identifier "nvidia"
    Driver "nvidia"
    BusID "PCI:1:0:0"
    #  Option "DPI" "96 x 96"
EndSection
```

Also this way you can adjust some NVIDIA settings if you encounter issues:

`/etc/X11/nvidia-xorg.conf.d/30-nvidia.conf`
```
Section "Screen"
    Identifier "nvidia"
    Device "nvidia"
    #  Option "AllowEmptyInitialConfiguration" "Yes"
    #  Option "UseDisplayDevice" "none"
EndSection
```

### External GPU setup

You can also use this in an external GPU setup. Make sure to load the *nvidia-modeset* and *nvidia-drm* modules and add the option `Option "AllowExternalGpus" "true"` to the *"Device"* section.

Change the auto-generated configuration to use the **internal display** on devices with multiple NVIDIA cards:

`/etc/X11/nvidia-xorg.conf.d/30-nvidia.conf`
```
Section "ServerLayout"
  Identifier "layout"
  Screen 0 "nvidia" 0 0
  Inactive "intel"
  Option  "AutoAddGPU" "false"
EndSection

Section "Device"
  Identifier "nvidia"
  Driver "nvidia"
  BusID "PCI:9:0:0"
  Option "AllowExternalGpus" "true"
  Option "ProbeAllGpus" "false"
  Option "HardDPMS" "false"
  Option "NoLogo" "true"
  Option "UseEDID" "false"
#    Option "UseDisplayDevice" "none"
EndSection

Section "Screen"
  Identifier "nvidia"
  Device "nvidia"
  Option "AllowEmptyInitialConfiguration" "Yes"
#  Option "UseDisplayDevice" "None"
EndSection
```

Remember to set the bus id to the correct graphics card.

### Automatically run window manager

For convenience you can create an `$XDG_CONFIG_HOME/X11/nvidia-xinitrc` file with your favorite window manager. (if using *nvidia-xrun* \< v.0.3.79 create `$HOME/.nvidia-xinitrc`)

```
if [ $# -gt 0 ]; then
  $*
else
  your-window-manager
fi
```

With it you do not need to specify the app and can simply execute:

```
$ nvidia-xrun
```

Since this method starts an isolated X server, it is also a good idea to get a copy of all the other configurations files that you have located at `/etc/X11/xorg.conf.d/`, except for your prior standard integrated GPU configurations.

### Use bbswitch to manage the NVIDIA card

> **Note:** nvidia-xrun > 0.3.78 should disable the card automatically so this method is unneccessary

When the NVIDIA card is not needed, *bbswitch* can be used to turn it off. The *nvidia-xrun* script will automatically take care of running a window manager and waking up the NVIDIA card. To achieve that, you need to:

Load the `bbswitch` module on boot:

```
# echo 'bbswitch' > /etc/modules-load.d/bbswitch.conf
```

Disable the `nvidia` module on boot:

```
# echo 'options bbswitch load_state=0 unload_state=1' > /etc/modprobe.d/bbswitch.conf 
```

After a reboot, the NVIDIA card will be off. This can be seen by querying `bbswitch`'s status:

```
$ cat /proc/acpi/bbswitch  
```

To force the card to turn on/off respectively run:

```
# echo OFF > /proc/acpi/bbswitch
# echo ON > /proc/acpi/bbswitch
```

For more about bbswitch see [Bumblebee-Project/bbswitch](https://github.com/Bumblebee-Project/bbswitch).

## Usage

### Start at boot

[Enable](Help/Reading.md#control-of-systemd-units) `nvidia-xrun-pm.service` - this shuts down the NVIDIA card during boot.

Once the system boots, from the virtual console, login to your user, and run `nvidia-xrun application`.

If above does not work, [switch](Keyboard_shortcuts.md#xorg-and-wayland) to unused virtual console and try again.

As mentioned before, running applications directly with `nvidia-xrun application` **does not work well**, so it is best to create an `nvidia-xinitrc` file as outlined earlier, and use `nvidia-xrun` to launch your window manager.

## Troubleshooting

### NVIDIA GPU fails to switch off or is set to be default

See [#Use bbswitch to manage the NVIDIA card](Nvidia-xrun.md#use-bbswitch-to-manage-the-nvidia-card).

If NVIDIA GPU still fails to switch off, or is somehow set to be default whenever you use or not `nvidia-xrun`, then you might likely need to blacklist specific modules (which were previously blacklisted by [Bumblebee](Bumblebee.md)). Create this file and restart your system:

`/usr/lib/modprobe.d/nvidia-xrun.conf`
```
blacklist nvidia
blacklist nvidia-drm
blacklist nvidia-modeset
blacklist nvidia-uvm
blacklist nouveau
```

There seems to be a race condition between `nvidia-xrun-pm.service` and `systemd-modules-load.service` which loads the `nvidia` modules. If the latter runs first, `nvidia-xrun-pm` will hang (actually the `tee` command) during device removal. If on the other hand `nvidia-xrun-pm` runs first then it will succeed, and later the modules will fail to load with an error (which is harmless but ugly). For this reason it might be better to always blacklist the above modules.

DRM kernel mode setting should be enabled for PRIME synchronization to work (for example on muxless devices where only the Intel GPU is connected to outputs). However, consider disabling it in case there is an issue. See [NVIDIA#DRM kernel mode setting](NVIDIA.md#drm-kernel-mode-setting)

On certain hardware, the NVIDIA GPU exposes two devices on the PCI bus: a 3D controller and an audio device. In this case, both devices need to be removed from the bus in order for the GPU to fully power down. This can be done by simply adding a line for the audio device bus id in `/etc/default/nvidia-xrun`, and the corresponding line in the function `turn_off_gpu` in `/usr/bin/nvidia-xrun` to remove the second device.
