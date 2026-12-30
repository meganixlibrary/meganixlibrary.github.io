---
title: "Getting Started"
source: "niri"
url: "https://github.com/niri-wm/niri/blob/8ed0da44d974c32c6877d2f4630c314da0717ecb/docs/wiki/Getting-Started.md"
license: "GPL-3.0-or-later"
---

# Getting Started

## Quick start

Use these commands to install niri with [DankMaterialShell](https://github.com/AvengeMedia/DankMaterialShell) for a fairly out-of-the-box experience.

Fedora:
```
sudo dnf copr enable avengemedia/dms
sudo dnf install niri dms
systemctl --user add-wants niri.service dms
```

Arch Linux:
```
sudo pacman -Syu niri xwayland-satellite xdg-desktop-portal-gnome xdg-desktop-portal-gtk alacritty dms-shell-niri matugen cava qt6-multimedia-ffmpeg
systemctl --user add-wants niri.service dms
```

Ubuntu 25.10 and above:
```
sudo add-apt-repository ppa:avengemedia/danklinux
sudo add-apt-repository ppa:avengemedia/dms
sudo apt install niri dms
```

After running these commands, log out, choose Niri in your display manager, and log back in.
Or, if not using a display manager, run `niri-session` on a TTY.

The default niri config will run Waybar, so you might get two bars on screen.
To fix this, stop Waybar with `pkill waybar` command, then open `~/.config/niri/config.kdl` and delete the `spawn-at-startup "waybar"` line.

Check the DankMaterialShell's [compositor setup page](https://danklinux.com/docs/dankmaterialshell/compositors#niri-configuration) to learn how to configure DMS-specific binds and other niri integrations.

## Slower and more considered start

The easiest way to get niri is to install one of the distribution packages.
Here are some of them: [Fedora COPR](https://copr.fedorainfracloud.org/coprs/yalter/niri/) and [nightly COPR](https://copr.fedorainfracloud.org/coprs/yalter/niri-git/) (which I maintain myself), [NixOS Flake](https://github.com/sodiboo/niri-flake), and some more from repology below, including a [pacstall package](https://pacstall.dev/packages/niri/) for Debian-based distros.
See the [Building](#building) section if you'd like to compile niri yourself and the [Packaging niri](Packaging-niri.md) page if you want to package niri.

[Packaging status](https://repology.org/project/niri/versions)

After installing, start niri from your display manager like GDM.
Press `Super`+`T` to run a terminal ([Alacritty]) and `Super`+`D` to run an application launcher ([fuzzel]).
To exit niri, press `Super`+`Shift`+`E`.

If you're not using a display manager, you should run `niri-session` (systemd/dinit) or `niri --session` (others) from a TTY.
The `--session` flag will make niri import its environment variables globally into the system manager and D-Bus, and start its D-Bus services.
The `niri-session` script will additionally start niri as a systemd/dinit service, which starts up a graphical session target required by some services like portals.

You can also run `niri` inside an existing desktop session.
Then it will open as a window, where you can give it a try.
Note that this windowed mode is mainly meant for development, so it is a bit buggy (in particular, there are issues with hotkeys).

Next, see the [list of important software](Important-Software.md) required for normal desktop use, like a notification daemon and portals.
Also, check the [configuration introduction](Configuration-Introduction.md) page to get started configuring niri.
There you can find links to other pages containing thorough documentation and examples for all options.
Finally, the [Xwayland](Xwayland.md) page explains how to run X11 applications on niri.

### Desktop environments

Some desktop environments and shells work with niri and can give a more out-of-the-box experience:

- [LXQt](https://lxqt-project.org/) officially supports niri, see [their wiki](https://github.com/lxqt/lxqt/wiki/ConfigWaylandSettings#general) for details on setting it up.
- Many [XFCE](https://www.xfce.org/) components work on Wayland, including niri. See [their wiki](https://wiki.xfce.org/releng/wayland_roadmap#component_specific_status) for details.
- There are complete desktop shells based on Quickshell that support niri, for example [DankMaterialShell](https://github.com/AvengeMedia/DankMaterialShell) and [Noctalia](https://github.com/noctalia-dev/noctalia-shell).
- You can run a [COSMIC](https://system76.com/cosmic/) session with niri using [cosmic-ext-extra-sessions](https://github.com/Drakulix/cosmic-ext-extra-sessions).

### NVIDIA

The NVIDIA drivers currently have an issue with high VRAM usage due to a heap reuse quirk.
You're recommended to apply a manual fix documented [here](Nvidia.md) if you run niri on an NVIDIA GPU.

NVIDIA GPUs can have problems running niri (for example, the screen remains black upon starting from a TTY).
Sometimes, the problems can be fixed.
You can try the following:

1. Update NVIDIA drivers. You need a GPU and drivers recent enough to support GBM.
2. Make sure kernel modesetting is enabled. This usually involves adding `nvidia-drm.modeset=1` to the kernel command line. Find and follow a guide for your distribution. Guides from other Wayland compositors can help.

### Asahi, ARM, and other kmsro devices

On some of these systems, niri fails to correctly detect the primary render device.
If you're getting a black screen when starting niri on a TTY, you can try to set the device manually.

First, find which devices you have:

```
$ ls -l /dev/dri/
drwxr-xr-x@       - root 14 мая 07:07 by-path
crw-rw----@   226,0 root 14 мая 07:07 card0
crw-rw----@   226,1 root 14 мая 07:07 card1
crw-rw-rw-@ 226,128 root 14 мая 07:07 renderD128
crw-rw-rw-@ 226,129 root 14 мая 07:07 renderD129
```

You will likely have one `render` device and two `card` devices.

Open the niri config file at `~/.config/niri/config.kdl` and put your `render` device path like this:

```kdl
debug {
    render-drm-device "/dev/dri/renderD128"
}
```

Save, then try to start niri again.
If you still get a black screen, try using each of the `card` devices.

### Nix/NixOS

There's a common problem of mesa drivers going out of sync with niri, so make sure your system mesa version matches the niri mesa version.
When this happens, you usually see a black screen when trying to start niri from a TTY.

Also, on Intel graphics, you may need a workaround described [here](https://wiki.nixos.org/wiki/Intel_Graphics).

### Virtual Machines

To run niri in a VM, make sure to enable 3D acceleration.

## Main Default Hotkeys

When running on a TTY, the Mod key is `Super`.
When running in a window, the Mod key is `Alt`.

The general system is: if a hotkey switches somewhere, then adding `Ctrl` will move the focused window or column there.

| Hotkey | Description |
| ------ | ----------- |
| `Mod`+`Shift`+`/` | Show a list of important niri hotkeys |
| `Mod`+`T` | Spawn `alacritty` (terminal) |
| `Mod`+`D` | Spawn `fuzzel` (application launcher) |
| `Super`+`Alt`+`L` | Spawn `swaylock` (screen locker) |
| `Mod`+`Q` | Close the focused window |
| `Mod`+`H` or `Mod`+`←` | Focus the column to the left |
| `Mod`+`L` or `Mod`+`→` | Focus the column to the right |
| `Mod`+`J` or `Mod`+`↓` | Focus the window below in a column |
| `Mod`+`K` or `Mod`+`↑` | Focus the window above in a column |
| `Mod`+`Ctrl`+`H` or `Mod`+`Ctrl`+`←` | Move the focused column to the left |
| `Mod`+`Ctrl`+`L` or `Mod`+`Ctrl`+`→` | Move the focused column to the right |
| `Mod`+`Ctrl`+`J` or `Mod`+`Ctrl`+`↓` | Move the focused window below in a column |
| `Mod`+`Ctrl`+`K` or `Mod`+`Ctrl`+`↑` | Move the focused window above in a column |
| `Mod`+`Shift`+`H` `J` `K` `L` or `Mod`+`Shift`+`←` `↓` `↑` `→` | Focus the monitor to the side |
| `Mod`+`Ctrl`+`Shift`+`H` `J` `K` `L` or `Mod`+`Ctrl`+`Shift`+`←` `↓` `↑` `→` | Move the focused column to the monitor to the side |
| `Mod`+`U` or `Mod`+`PageDown` | Switch to the workspace below |
| `Mod`+`I` or `Mod`+`PageUp` | Switch to the workspace above |
| `Mod`+`Ctrl`+`U` or `Mod`+`Ctrl`+`PageDown` | Move the focused column to the workspace below |
| `Mod`+`Ctrl`+`I` or `Mod`+`Ctrl`+`PageUp` | Move the focused column to the workspace above |
| `Mod`+`Shift`+`U` or `Mod`+`Shift`+`PageDown` | Move the focused workspace down |
| `Mod`+`Shift`+`I` or `Mod`+`Shift`+`PageUp` | Move the focused workspace up |
| `Mod`+`[` | Consume or expel the focused window to the left |
| `Mod`+`]` | Consume or expel the focused window to the right |
| `Mod`+`R` and `Mod`+`Shift`+`R` | Toggle between preset column widths forward and back |
| `Mod`+`M` | Maximize window |
| `Mod`+`C` | Center column within view |
| `Mod`+`-` | Decrease column width by 10% |
| `Mod`+`=` | Increase column width by 10% |
| `Mod`+`Shift`+`-` | Decrease window height by 10% |
| `Mod`+`Shift`+`=` | Increase window height by 10% |
| `Mod`+`Ctrl`+`R` | Reset window height back to automatic |
| `Mod`+`Shift`+`F` | Toggle full-screen on the focused window |
| `Mod`+`V` | Move the focused window between the floating and the tiling layout |
| `Mod`+`Shift`+`V` | Switch focus between the floating and the tiling layout |
| `PrtSc` | Take an area screenshot. Select the area to screenshot with mouse, then press Space to save the screenshot, or Escape to cancel |
| `Alt`+`PrtSc` | Take a screenshot of the focused window to clipboard and to `~/Pictures/Screenshots/` |
| `Ctrl`+`PrtSc` | Take a screenshot of the focused monitor to clipboard and to `~/Pictures/Screenshots/` |
| `Mod`+`Shift`+`E` or `Ctrl`+`Alt`+`Delete` | Exit niri |

## Building

First, install the dependencies for your distribution.

- Ubuntu 24.04:

    ```sh
    sudo apt-get install -y gcc clang libudev-dev libgbm-dev libxkbcommon-dev libegl1-mesa-dev libwayland-dev libinput-dev libdbus-1-dev libsystemd-dev libseat-dev libpipewire-0.3-dev libpango1.0-dev libdisplay-info-dev
    ```

- Fedora:

    ```sh
    sudo dnf install gcc libudev-devel libgbm-devel libxkbcommon-devel wayland-devel libinput-devel dbus-devel systemd-devel libseat-devel pipewire-devel pango-devel cairo-gobject-devel clang libdisplay-info-devel
    ```

Next, get latest stable Rust: https://rustup.rs/

Then, build niri with `cargo build --release`.

Check Cargo.toml for a list of build features.
For example, you can replace systemd integration with dinit integration using `cargo build --release --no-default-features --features dinit,dbus,xdp-gnome-screencast`.

> **Warning:** Do NOT build with `--all-features`!
>
> Some features are meant only for development use.
> For example, one of the features enables collection of profiling data into a memory buffer that will grow indefinitely until you run out of memory.

### NixOS/Nix

We have a community-maintained flake which provides a devshell with required dependencies. Use `nix build` to build niri, and then run `./results/bin/niri`.

If you're not on NixOS, you may need [NixGL](https://github.com/nix-community/nixGL) to run the resulting binary:

```sh
nix run --impure github:guibou/nixGL -- ./results/bin/niri
```

### Manual Installation

If installing directly without a package, the recommended file destinations are slightly different.
In this case, put the files in the directories indicated in the table below.
These may vary depending on your distribution.

Don't forget to make sure that the path to `niri` in niri.service is correct.
This defaults to `/usr/bin/niri`.

| File | Destination |
| ---- | ----------- |
| `target/release/niri` | `/usr/local/bin/` |
| `resources/niri-session` | `/usr/local/bin/` |
| `resources/niri.desktop`  | `/usr/local/share/wayland-sessions/` |
| `resources/niri-portals.conf` | `/usr/local/share/xdg-desktop-portal/` |
| `resources/niri.service` (systemd) | `/etc/systemd/user/` |
| `resources/niri-shutdown.target` (systemd) | `/etc/systemd/user/` |
| `resources/dinit/niri` (dinit) | `/etc/dinit.d/user/` |
| `resources/dinit/niri.target` (dinit) | `/etc/dinit.d/user/` |

[Alacritty]: https://github.com/alacritty/alacritty
[fuzzel]: https://codeberg.org/dnkl/fuzzel
