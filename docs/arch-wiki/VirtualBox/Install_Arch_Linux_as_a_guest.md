---
title: "VirtualBox/Install Arch Linux as a guest"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/VirtualBox/Install_Arch_Linux_as_a_guest"
license: "GFDL-1.3-or-later"
categories: ["Installation process", "Hypervisors"]
revision: 828792
updated: "2025-03-13"
---

# VirtualBox/Install Arch Linux as a guest

**Related articles**

- [VirtualBox](../VirtualBox.md)

This article is about installing Arch Linux in [VirtualBox](../VirtualBox.md).

Boot the Arch installation media through one of the virtual machine's virtual drives. Then, complete the installation of a basic Arch system as explained in the [Installation guide](https://wiki.archlinux.org/title/Installation_guide).

## Installation

### Installation in EFI mode (optional)

Enabling EFI for Arch as guest is optional. If you want to install Arch Linux in EFI mode inside VirtualBox, you must change the firmware mode for the virtual machine. This must be done before installing Arch as guest, changing the option afterwards will result in an unbootable machine unless the setting is reverted.

To enable EFI for a virtual machine using the graphical interface, open the settings of the virtual machine, choose *System* item from the panel on the left and *Motherboard* tab from the right panel, and check the checkbox *Enable EFI (special OSes only)*.

Alternatively the same can be accomplished from the command line using *VBoxManage*:

```
$ VBoxManage modifyvm "Virtual machine name" --firmware efi
```

`efi` will set the firmware for the virtual machine to EFI with the [bitness](../Unified_Extensible_Firmware_Interface.md#uefi-firmware-bitness) matching the virtual machine's CPU. To get a specific EFI bitness, set the firmware to `efi64` for x86_64 EFI or `efi32` for IA32 EFI.

After selecting the kernel from the Arch Linux installation media's menu, the media will hang for a minute or two and will continue to boot the kernel normally afterwards. Be patient.

### Install the Guest Additions

VirtualBox [Guest Additions](https://www.virtualbox.org/manual/ch04.html) provides drivers and applications that optimize the guest operating system including improved image resolution and better control of the mouse. Within the installed guest system, [install](../Help/Reading.md#installation-of-packages):

- [virtualbox-guest-utils](https://archlinux.org/packages/?name=virtualbox-guest-utils) for VirtualBox Guest utilities with X support
- [virtualbox-guest-utils-nox](https://archlinux.org/packages/?name=virtualbox-guest-utils-nox) for VirtualBox Guest utilities without X support

> **Tip:**
> - You can alternatively install the Guest Additions with the ISO from the [virtualbox-guest-iso](https://archlinux.org/packages/?name=virtualbox-guest-iso) package, provided you installed this on the host system. To do this, go to the device menu click Insert Guest Additions CD Image.
> - To recompile the vbox kernel modules, run `rcvboxadd setup` as root.

The guest additions running on your guest, and the VirtualBox application running on your host must have matching versions, otherwise the guest additions (like shared clipboard) may stop working. If you upgrade your guest (e.g. `pacman -Syu`), make sure your VirtualBox application on this host is also the latest version. "Check for updates" in the VirtualBox GUI is sometimes not sufficient; check the [VirtualBox.org](https://www.virtualbox.org/) website.

## Configuration

### Load the VirtualBox kernel modules

To load the modules automatically, [enable](../Help/Reading.md#control-of-systemd-units) `vboxservice.service` which loads the modules and synchronizes the guest's system time with the host.

To load the modules manually, type:

```
# modprobe -a vboxguest vboxsf vboxvideo
```

### Set optimal framebuffer resolution

See [VirtualBox#Set guest starting resolution](tips-and-tricks.md#set-guest-starting-resolution).

### Launch the VirtualBox guest services

After the rather big installation step dealing with VirtualBox kernel modules, now you need to start the guest services. The guest services are actually just a binary executable called `VBoxClient` which will interact with your X Window System. `VBoxClient` manages the following features:

- shared clipboard and drag and drop between the host and the guest;
- seamless window mode;
- the guest display is automatically resized according to the size of the guest window;
- checking the VirtualBox host version

All of these features can be enabled independently with their dedicated flags:

```
$ VBoxClient --clipboard
$ VBoxClient --draganddrop
$ VBoxClient --seamless
$ VBoxClient --checkhostversion
$ VBoxClient --vmsvga
```

Notice that `VBoxClient` can only be called with one flag at a time, each call spawning a dedicated service process. As a shortcut, the `VBoxClient-all` bash script enables all of these features.

[virtualbox-guest-utils](https://archlinux.org/packages/?name=virtualbox-guest-utils) installs `/etc/xdg/autostart/vboxclient.desktop` that launches `VBoxClient-all` on logon. If your [desktop environment](../Desktop_environment.md) or [window manager](../Window_manager.md) does not support [XDG Autostart](../XDG_Autostart.md), you will need to set up autostarting yourself, see [Autostarting#On desktop environment startup](../Autostarting.md#on-desktop-environment-startup) and [Autostarting#On window manager startup](../Autostarting.md#on-window-manager-startup) for more details.

VirtualBox can also synchronize the time between the host and the guest, to do this, [start/enable](../Help/Reading.md#control-of-systemd-units) the `vboxservice.service`.

Now, you should have a working Arch Linux guest. Note that features like clipboard sharing are disabled by default in VirtualBox, and you will need to turn them on in the per-VM settings if you actually want to use them (e.g. *Settings > General > Advanced > Shared Clipboard*).

### Auto-resize Guest Display

This option will automatically change the resolution of the Arch guest, whenever the window of the virtual machine is resized. This option is enabled by default, and in graphical interface is located at *View > Auto-resize Guest Display*. When using KDE Plasma, on GUI login screen (Session) select *Plasma (X11)* instead of the default session *Plasma (Wayland)*, which does not work with auto-resize.

### Hardware acceleration

Hardware acceleration can be activated in the VirtualBox options. The [GDM](../GDM.md) display manager 3.16+ is known to break hardware acceleration support. [\[1\]](https://bugzilla.gnome.org/show_bug.cgi?id=749390) So if you get issues with hardware acceleration, try out another display manager (lightdm seems to work fine). [\[2\]](https://bbs.archlinux.org/viewtopic.php?id=200025) [\[3\]](https://bbs.archlinux.org/viewtopic.php?pid=1607593#p1607593)

If the hardware acceleration does not work as expected, try changing the *Graphics Controller* option found under the *Screen* tab in the *Display* options of the settings GUI. It seems that depending on the host GPU type, not all emulated controllers work equally well.

### Enable shared folders

Shared folders are managed on the host, in the settings of the Virtual Machine accessible via the GUI of VirtualBox, in the *Shared Folders* tab. There, *Folder Path*, the name of the mount point identified by *Folder name*, and options like *Read-only*, *Auto-mount* and *Make permanent* can be specified. These parameters can be defined with the `VBoxManage` command line utility. See [there for more details](https://www.virtualbox.org/manual/ch04.html#sharedfolders).

No matter which method you will use to mount your folder, all methods require some steps first.

To avoid this issue `/sbin/mount.vboxsf: mounting failed with the error: No such device`, make sure the `vboxsf` kernel module is properly loaded. It should be, since we enabled all guest kernel modules previously.

Two additional steps are needed in order for the mount point to be accessible from users other than root:

- the [virtualbox-guest-utils](https://archlinux.org/packages/?name=virtualbox-guest-utils) package created a group `vboxsf` (done in a previous step);
- your user must be in `vboxsf` [user group](../Users_and_groups.md#group-management).

#### Manual mounting

Use the following command to mount your folder in your Arch Linux guest:

```
# mount -t vboxsf -o gid=vboxsf shared_folder_name mount_point_on_guest_system
```

where `shared_folder_name` is the *Folder name* assigned by the hypervisor when the share was created.

If the user is not in the *vboxsf* group, to give them access to our mountpoint we can specify the [mount(8)](https://man.archlinux.org/man/mount.8) options `uid=` and `gid=` with the corresponding values of the user. These values can obtained from the `id` command run against this user. For example:

```
# mount -t vboxsf -o uid=1000,gid=1000 home /mnt
```

#### Automounting

> **Note:** Automounting requires the `vboxservice.service` to be [enabled](../Help/Reading.md#control-of-systemd-units)/[started](../Help/Reading.md#control-of-systemd-units).

In order for the automounting feature to work you must have checked the auto-mount checkbox in the GUI or used the optional `--automount` argument with the command `VBoxManage sharedfolder`.

The shared folder should now appear as `/media/sf_shared_folder_name`. If users cannot access the shared folders, check that `/media` has [permissions](../File_permissions_and_attributes.md) `755` or is owned by the `vboxsf` group if using permissions `750`. This is currently not the default if the `/media` directory is created by `vboxservice.service`.

You can use symlinks if you want to have a more convenient access and avoid to browse in that directory, e.g.:

```
$ ln -s /media/sf_shared_folder_name ~/my_documents
```

#### Mount at boot

You can mount your directory with [fstab](../Fstab.md). However, to prevent startup problems with systemd, `noauto,x-systemd.automount` should be added to `/etc/fstab`. This way, the shared folders are mounted only when those mount points are accessed and not during startup. This can avoid some problems, especially if the guest additions are not loaded yet when systemd reads fstab and mounts the partitions.

```
sharedFolderName  /path/to/mntPtOnGuestMachine  vboxsf  uid=user,gid=group,rw,dmode=700,fmode=600,noauto,x-systemd.automount 
```

- `sharedFolderName`: the value from the VirtualMachine's *Settings > SharedFolders > Edit > FolderName* menu. This value can be different from the name of the real folder name on the host machine. To see the VirtualMachine's *Settings* go to the host OS VirtualBox application, select the corresponding virtual machine and click on *Settings*.
- `/path/to/mntPtOnGuestMachine`: if not existing, this directory should be created manually (for example by using [mkdir](../Core_utilities.md#essentials)).
- `dmode`/`fmode` are directory/file permissions for directories/files inside `/path/to/mntPtOnGuestMachine`.

As of 2012-08-02, mount.vboxsf does not support the `nofail` option:

```
desktop  /media/desktop  vboxsf  uid=user,gid=group,rw,dmode=700,fmode=600,nofail  0  0
```

## Troubleshooting

### Access serial port from guest

See [Working with the serial console#Connect using a terminal emulator program](../Working_with_the_serial_console.md#connect-using-a-terminal-emulator-program).

### TTY text too small during installation

From the host, VirtualBox Manager, set the Display Scale-factor to 2.00 or 3.00.

### Guest freezes after starting Xorg

Faulty or missing drivers may cause the guest to freeze after starting Xorg, see for example [\[4\]](https://bbs.archlinux.org/viewtopic.php?pid=1167838) and [\[5\]](https://bbs.archlinux.org/viewtopic.php?id=156079). Try disabling 3D acceleration in *Settings > Display*, and check if all [Xorg](../Xorg.md) drivers are installed.

### Fullscreen mode shows blank screen

On some window managers ([i3](../I3.md), [awesome](../Awesome.md)), VirtualBox has issues with fullscreen mode properly due to the overlay bar. To work around this issue, disable *Show in Full-screen/Seamless* option in *Guest Settings > User Interface > Mini ToolBar*. See the [upstream bug report](https://www.virtualbox.org/ticket/14323) for more information.

If the guest's screen goes black above a certain size (e.g. above 2048 pixels wide), increasing the *Settings > Display > Screen > Video Memory* can help.

### Linux guests have slow/distorted audio

The AC97 audio driver within the Linux kernel occasionally guesses the wrong clock settings when running inside VirtualBox, leading to audio that is either too slow or too fast. To fix this, create a file in `/etc/modprobe.d/` with the following line:

```
options snd_intel8x0 ac97_clock=48000
```

### Linux guests have slow/laggy audio

In some cases, audio can have laggy performance (for example lag behind video when streaming video online). A possible workaround can be to use the Intel HD Audio controller in VirtualBox and disable its [power saving](../Advanced_Linux_Sound_Architecture/Troubleshooting.md#power-saving) by adding the following line in a file in `/etc/modprobe.d/` in the guest OS:

```
options snd_hda_intel power_save=0 power_save_controller=N
```

### Arch: pacstrap script fails

If you used *pacstrap* to also [#Install the Guest Additions](Install_Arch_Linux_as_a_guest.md#install-the-guest-additions) **before** performing a first boot into the new guest, you will need to `umount -l /mnt/dev` as root before using *pacstrap* again; a failure to do this will render it unusable.

### Windows host: VERR_ACCESS_DENIED

To access the raw VMDK image on a Windows host, run the VirtualBox GUI as administrator.

### No hardware 3D acceleration in Arch Linux guest

[virtualbox-guest-utils](https://archlinux.org/packages/?name=virtualbox-guest-utils) package as of version 5.2.16-2 does not contain the file `VBoxEGL.so`. This causes the Arch Linux guest to not have proper 3D acceleration. See [FS#49752](https://bugs.archlinux.org/task/49752).

To deal with this problem, apply the patch set at [FS#49752#comment152254](https://bugs.archlinux.org/task/49752#comment152254). Some fix to the patch set is required to make it work for version 5.2.16-2.

### Plasma resets guest's resolution to 800×600

See [KDE#Cannot change screen resolution when running in a virtual machine](../KDE/troubleshooting.md#cannot-change-screen-resolution-when-running-in-a-virtual-machine).

### Black screen with Plasma-X11 minimal install

If you used [plasma-desktop](https://archlinux.org/packages/?name=plasma-desktop) minimal install instead of [plasma](https://archlinux.org/groups/x86_64/plasma/) (which includes Wayland support), then probably you will have black screen with cursor after starting Plasma-X11 session.

To fix this, resize the VirtualBox window several times, then set resolution manually in VirtualBox window itself by: *View > Virtual Screen 1 > Resize to 1024x768* (or other resolution you like).

Then [install](../Help/Reading.md#installation-of-packages) [kscreen](https://archlinux.org/packages/?name=kscreen).

Open in KDE launcher *System Settings > Startup and Shutdown > Background Services*, stop and unselect *KScreen2* and save settings. Issue should go away forever.
