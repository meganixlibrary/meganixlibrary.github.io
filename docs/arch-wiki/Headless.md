---
title: "Headless"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Headless"
license: "GFDL-1.3-or-later"
categories: ["Remote desktop"]
revision: 881156
updated: "2026-07-10"
---

# Headless

**Related articles**

- [Xorg](Xorg.md)
- [Wayland](Wayland.md)
- [xrandr](Xrandr.md)
- [Multihead](Multihead.md)
- [OpenSSH](OpenSSH.md)

> **This article or section is a candidate for moving to Remote desktop.** **Notes:** The page is not about "headless" systems, but about setting up remote desktop. (Discuss in [Talk:Headless](https://wiki.archlinux.org/title/Talk:Headless))

A **headless** computer is one which does not have a connected monitor, keyboard and mouse. This is common for servers or remote systems where you would access the system over the network. This article describes different methods for how to set up a headless server that can provide a GUI desktop over the network.

> **Note:** The terms used in this article are very specific to avoid confusion:
> - **Monitor** refers to a **physical** display device, such as an LCD panel.
> - **Screen** refers to an X-Window screen (a virtual screen for remote desktop).
> - **Server** refers to the remote computer you want to access.
> - **Client** refers the computer where you are physically at.

## Some common tools

These are some of the existing tools available to solve the headless remote desktop problem. Some of these tools are used in the Solutions chapter later on.

### VNC remote desktop client + server

Old but very common remote desktop technology. Common on Linux. This is desktop oriented and usually shows a pixel perfect copy of the server desktop. VNC will usually only send updates over the network to the client if something changes on screen.

### RDP remote desktop client + server

Similar to VNC but more common on Windows. RDP is very similar in use case and technology to VNC but has more functionalty.

### Sunshine server + Moonlight client

A "game streaming"-oriented solution that works well also for remote desktops. This solution will continuously send a video stream from the server to the client. Since video compression is not directly suited for pixel perfect replication it will sometimes show a picture with slight artifacts. [Sunshine](https://docs.lizardbyte.dev/projects/sunshine/latest/index.html) is the server software and [Moonlight](https://moonlight-stream.org/) is the client application. Since this solution streams at a very low level from the server it is compatible with both X and Wayland and works most GPUs. Some drawbacks of this solution is 1) it uses multiple ports and protocols and is therefore more difficult to tunnel over the internet than RDP and VNC and 2) uses more network bandwidth than RDP and VNC.

### Rustdesk, Anydesk

[Rustdesk](https://rustdesk.com/) and [Anydesk](https://anydesk.com/en) have nonstandard protocols so therefore provide both the client and server software. They are still a bit immature on Wayland.

### Network KVMs

This is a hardware unit connected to the server, both to the display port and a USB port. This will emulate a monitor and keyboard+mouse and present this to the client (usually via a web page). The main drawback is that the picture quality is sometimes not very good and the picture resolution is limited, of course depending on KVM solution. For more enterprise grade servers, the network KVM is usually built into the server (e.g. HP ILO or Dell IDRAC).

### Monitor dummy plug

A dummy plug is a plug that is inserted into the display port or hdmi ports on the server. It acts as a monitor to the GPU. The sole purpose is to trick the GPU into thinking it is connected to a monitor. That is sometimes required before the GPU will display something, like for example a desktop GUI. The benefit is that you can mirror the screen via some remote desktop solution but the drawback is that you can no longer see the output of the monitor so troubleshooting is sometimes tricky. If you want to search the Internet for a plug to purchase, search for "hdmi plug" or "display port plug", possibly also adding "virtual display adapter".

### Virtual display

Virtual displays can be created using the [VKMS](https://docs.kernel.org/gpu/vkms.html) (Virtual Kernel Mode Setting) or [EVDI](DisplayLink.md) (Extensible Virtual Display Interface) kernel modules. They emulate DRM devices, allowing Xorg or Wayland to treat them as physical outputs.

### Other tools

See [List of applications/Internet#Remote desktop](List_of_applications/Internet/remote-desktop.md).

## Common problems

When trying to set up a remote desktop, some problems are usually encountered. We note them here for information.

### A monitor needs to be connected and turned on

Most remote desktop solutions will mirror whatever is on the monitor over the network to the client. This will however require that a monitor is connected and turned on, otherwise the GPU driver will often refuse to allow the desktop to start. A monitor that is turned on will also consume unnecessary power.

### Resizing desktop to client window does not work

Most remote desktop solutions do not support resizing of the remote desktop to fit the client window. As a fallback, it is often possible to change the resolution of the desktop.

### Keys do not present correctly

Pressing keys on the client keyboard will cause the wrong characters on screen. This is a complex problem and involves both the client and server desktops, as well as the remote desktop software used. Can be solved, but may require some trial and error to find the right combination.

### Slow screen updates

Some solutions are slower than others. It is necessary to try multiple solutions to find a good solution to this problem.

### GPU acceleration not used

Some solutions will fall back to SW driven GUI for the desktop. That may not be a performance problem but may cause problems running some 3D software that require some features that are not emulated in the SW graphics pipeline.

### High CPU usage

Something to watch out for is high CPU usage, both in use and when idling and both on server and client. Game streaming solutions seem to have less focus on low power usage.

## Solutions

This chapter contains solutions for how to build a remote desktop solution to a headless server with the following requirements:

1. Fully headless. No monitor or monitor plug required.
2. Desktop resize supported. Should resize to size of client window.
3. Low CPU usage.
4. GPU accelerated.

### Labwc/sway/wayfire with wayvnc

This solution does not mirror the desktop shown on a physical monitor. Instead a fully virtual monitor is used. The requirements above are fulfilled.

1. Install [labwc](Labwc.md) on the server. This probably works also for any other desktop based on wlroots. Known to also work are sway or wayfire.
2. Install [wayvnc-git](https://aur.archlinux.org/packages/wayvnc-git/) (AUR) on the server.
3. Use the following example script to start the desktop with labwc:

```
#!/bin/bash
# Example script to start a headless desktop + VNC server
export WLR_BACKENDS=headless
export WLR_LIBINPUT_NO_DEVICES=1
#export WLR_RENDER_DRM_DEVICE=/dev/dri/renderD128 # Only needed for wayfire
labwc >& labwc.log &
sleep 5
export WAYLAND_DISPLAY=wayland-0 # change to wayland-1 for other than labwc
wayvnc 0.0.0.0 >& wayvnc.log &
```

Use the [TigerVNC](TigerVNC.md) client to access the remote desktop. This VNC client supports proper window resizing.

### GNOME

The [gnome-remote-desktop](https://archlinux.org/packages/?name=gnome-remote-desktop) package provides headless modes, see its comprehensive [documention](https://gitlab.gnome.org/GNOME/gnome-remote-desktop).

To test it locally without extensive setup, see the examples in <https://gitlab.gnome.org/GNOME/mutter/-/merge_requests/1698>.

### KDE

For X11, this can be achieved by using TigerVNC both for the client and server. For Wayland, no method has yet been found.

### Custom EDID file

> **The factual accuracy of this article or section is disputed.** **Reason:** A "headless" computer is one which does not have a connected monitor. Tricking the system to think that a monitor is connected is not "headless". Why is this necessary? (Discuss in [Talk:Headless](https://wiki.archlinux.org/title/Talk:Headless))

A custom EDID (Extended Display Identification Data) file can be added via a [kernel parameter](Kernel_parameters.md) to trick the system that there is a monitor plugged in even though there is not any present nor physically plugged in.[\[1\]](https://www.azdanov.dev/articles/2025/how-to-create-a-virtual-display-for-sunshine-on-arch-linux). This can be used to save money from buying dummy plugs and allow for resolutions that normal dummy plugs would not support (such as 3440x1440). Premade EDID files can be acquired [here](https://git.linuxtv.org/v4l-utils.git/tree/utils/edid-decode/data)

Once you have downloaded an EDID file that has what you need, you will then have to create a directory for the file. After making the directory, move or copy the EDID file to the directory.

```
# mkdir -p /usr/lib/firmware/edid
# mv samsung-q800t-hdmi2.1 /usr/lib/firmware/edid/
```

The outputs on your GPU must be identified and a free output must be available, replacing `HDMI-A-1` in the next step with the appropriate output.

`$ for p in /sys/class/drm/*/status; do con=${p%/status}; echo -n "${con#*/card?-}: "; cat $p; done`
```
DP-1: disconnected
HDMI-A-1: disconnected
VGA-1: disconnected
```

Add the following [kernel parameters](Kernel_parameters.md) afterwards

```
drm.edid_firmware=HDMI-A-1:edid/samsung-q800t-hdmi2.1 video=HDMI-A-1:e
```

Update your initial image creator's config to include the EDID file. This one is for [mkinitcpio](Mkinitcpio.md)'s `mkinitcpio.conf`.

```
FILES=(/usr/lib/firmware/edid/samsung-q800t-hdmi2.1)
```

Afterwards, regenerate the [initramfs](Arch_boot_process.md#initramfs)

### VKMS

This example shows how to run KDE Wayland and Sunshine, but other options are possible.

Virtual Kernel Mode Setting ([VKMS](https://docs.kernel.org/gpu/vkms.html)) is a software-only KMS driver that allows for a virtual display output without physical hardware connected.

Load the `vkms` [kernel module](Kernel_module.md). Enabling the virtual cursor is often necessary for remote desktop applications.

```
# modprobe vkms enable_cursor=1
```

Identify which card corresponds to your physical GPU and which corresponds to VKMS:

```
$ ls -l /sys/class/drm/card*/device/driver
```

KDE compositor can use the [KWIN_DRM_DEVICES](KDE/troubleshooting.md#method-2-kwin_drm_devices-kwin-specific) environment variable to split rendering and output responsibilities.

```
export XDG_SESSION_TYPE=wayland
export KWIN_FORCE_SW_CURSOR=1
# Example: Render on Intel (card1), Output to VKMS (card2)
export KWIN_DRM_DEVICES=/dev/dri/card1:/dev/dri/card2

# Start KDE
dbus-run-session startplasma-wayland &
sleep 5

# Start Sunshine
sunshine &
```

### EVDI

This method uses [evdi](DisplayLink.md) to create a virtual connector and `Xorg` with the `modesetting` driver to simulate a physical display.

> **Note:** While functional, this `evdi` method is a proof of concept compared to the VKMS approach.

Install [evdi-dkms](https://aur.archlinux.org/packages/evdi-dkms/) (AUR) and load the module.

```
# modprobe evdi initial_device_count=1
```

Define a virtual device and monitor. Use `lspci -nnd ::03xx` to find GPU's BusID (e.g., `00:02.0` becomes `PCI:0:2:0`).

`/etc/X11/xorg.conf.d/20-evdi.conf`
```
Section "Device"
    Identifier "gpu"
    Driver     "modesetting"
    BusID      "PCI:0:2:0" 
EndSection

Section "Monitor"
    Identifier "VirtualMonitor"
    Option     "Enable" "true"
EndSection

Section "Screen"
    Identifier   "Default Screen"
    Device       "gpu"
    Monitor      "VirtualMonitor"
    DefaultDepth 24
    SubSection "Display"
        Modes "1920x1080"
    EndSubSection
EndSection
```

Start Xorg in the background.

```
# Xorg :0 -noreset -novtswitch -sharevts +extension MIT-SHM &
$ export DISPLAY=:0
```

Use `cvt` to generate a valid modeline for your desired resolution.

```
$ cvt 1920 1080 60
```

Use the output from the `cvt` command to define the new mode. Your output device name, e.g., DVI-I-1-1, may vary; check `xrandr --listmonitors`).

```
$ xrandr --newmode "1920x1080_60.00" 173.00 1920 2048 2248 2576 1080 1083 1088 1120 -hsync +vsync
$ xrandr --addmode DVI-I-1-1 "1920x1080_60.00"
$ xrandr --output DVI-I-1-1 --mode "1920x1080_60.00"
```

Start your Desktop Environment and the streaming server.

```
$ startplasma-x11 &
$ sunshine &
```
