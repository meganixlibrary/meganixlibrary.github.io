---
title: "VirtualBox: Installation steps for Arch Linux hosts"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/VirtualBox#Installation_steps_for_Arch_Linux_hosts"
license: "GFDL-1.3-or-later"
categories: ["Hypervisors", "Oracle"]
revision: 882201
updated: "2026-07-23"
part_of: "VirtualBox.md"
---

# VirtualBox: Installation steps for Arch Linux hosts

In order to launch VirtualBox virtual machines on your Arch Linux box, follow these installation steps.

## Install the core packages

[Install](../Help/Reading.md#installation-of-packages) the [virtualbox](https://archlinux.org/packages/?name=virtualbox) package. You will also need [virtualbox-host-dkms](https://archlinux.org/packages/?name=virtualbox-host-dkms) for host modules.

To compile the VirtualBox modules, it will also be necessary to install the appropriate headers package(s) for your installed kernel(s) (e.g. [linux-headers](https://archlinux.org/packages/?name=linux-headers) for [linux](https://archlinux.org/packages/?name=linux)). [\[1\]](https://lists.archlinux.org/archives/list/arch-dev-public@lists.archlinux.org/message/X6D3UNFV6TXYYNF74ES2AX5ETREAIBCG/) When either VirtualBox or the kernel is updated, the kernel modules will be automatically recompiled thanks to the [DKMS](../Dynamic_Kernel_Module_Support.md) [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks).

## Sign modules

When using a custom kernel with `CONFIG_MODULE_SIG_FORCE` option enabled, you must sign your modules with a key generated during kernel compilation.

You can sign the modules by executing the following command as root:

```
# find "/lib/modules/$(uname -r)/" '(' -name 'vboxdrv.ko*' -o -name 'vboxnetadp.ko*' -o -name 'vboxnetflt.ko*' ')' -exec /lib/modules/$(uname -r)/build/scripts/sign-file sha256 /lib/modules/$(uname -r)/build/certs/signing_key.pem /lib/modules/$(uname -r)/build/certs/signing_key.x509 {} ';'
```

> **Note:** Hashing algorithm does not have to match the one configured, but it must be built into the kernel.

If you experience an error such as the following:

```
At main.c:171:
- SSL error:FFFFFFFF80000002:system library::No such file or directory: crypto/bio/bss_file.c:67
- SSL error:10000080:BIO routines::no such file: crypto/bio/bss_file.c:75
sign-file: certs/signing_key.pem
```

Then run the command `cd /lib/modules/$(uname -r)/build` to navigate to your kernel tree folder and check if the `certs` folder actually has a `signing_key.pem` file. If not, create a file somewhere on your system (does not have to be in the kernel tree folder) named `x509.genkey` with the following contents (based on [Gentoo:Signed kernel module support#Building the kernel with proper keys](https://wiki.gentoo.org/wiki/Signed_kernel_module_support#Building_the_kernel_with_proper_keys)):

```
[ req ]
default_bits = 4096
distinguished_name = req_distinguished_name
prompt = no
string_mask = utf8only
x509_extensions = myexts

[ req_distinguished_name ]
CN = Modules

[ myexts ]
basicConstraints=critical,CA:FALSE
keyUsage=digitalSignature
subjectKeyIdentifier=hash
authorityKeyIdentifier=keyid
```

Then run `openssl req -new -nodes -utf8 -sha512 -days 36500 -batch -x509 -config x509.genkey -outform DER -out signing_key.x509 -keyout signing_key.pem` in the directory you created the `x509.genkey` file and move the resulting files to the `certs` directory in the kernel tree folder, then run `mokutil --import signing_key.x509` as root. You should then be able to rerun the signing command without an error.

If this still does not work, try updating your kernel to a newer version that has signing files already available (most kernel packages should), or if you are [compiling your own](../Kernel.md#compilation), make sure that you copy the `src/(kernel version)/certs/signing_key.x509` and `src/(kernel version)/certs/signing_key.pem` from the folder you are building the kernel with to the `/lib/modules/$(uname -r)/build/certs` directory after you have built the kernel and are running it.

## Load the VirtualBox kernel modules

[virtualbox-host-dkms](https://archlinux.org/packages/?name=virtualbox-host-dkms) uses `systemd-modules-load.service` to load VirtualBox modules automatically at boot time. For the modules to be loaded after installation, either reboot or load the modules once manually; the list of modules can be found in `/usr/lib/modules-load.d/virtualbox-host-dkms.conf`.

> **Note:** If you do not want the VirtualBox modules to be automatically loaded at boot time, you have to mask the default `/usr/lib/modules-load.d/virtualbox-host-dkms.conf` by creating an empty file (or symlink to `/dev/null`) with the same name in `/etc/modules-load.d/`.

Among the [kernel modules](../Kernel_module.md) VirtualBox uses, there is a mandatory module named `vboxdrv`, which must be loaded before any virtual machines can run.

To load the module manually, run:

```
# modprobe vboxdrv
```

The following modules are only required in advanced configurations:

- `vboxnetadp` and `vboxnetflt` are both needed when you intend to use the [bridged](https://www.virtualbox.org/manual/ch06.html#network_bridged) or [host-only networking](https://www.virtualbox.org/manual/ch06.html#network_hostonly) feature. More precisely, `vboxnetadp` is needed to create the host interface in the VirtualBox global preferences, and `vboxnetflt` is needed to launch a virtual machine using that network interface.

> **Note:** If the VirtualBox kernel modules were loaded in the kernel while you updated the modules, you need to reload them manually to use the new updated version. To do it, run `vboxreload` as root.

## Accessing host USB devices in guest

To use the USB ports of your host machine in your virtual machines, add users that will be authorized to use this feature to the `vboxusers` [user group](../Users_and_groups.md#group-management).

## Guest additions

It is also recommended to install the [virtualbox-guest-iso](https://archlinux.org/packages/?name=virtualbox-guest-iso) package on the host running VirtualBox. This package will act as a disc image that can be used to install the guest additions onto guest systems other than Arch Linux. The *.iso* file will be located at `/usr/lib/virtualbox/additions/VBoxGuestAdditions.iso`, and may have to be mounted manually inside the virtual machine. Once mounted, you can run the guest additions installer inside the guest. For Arch Linux guest also see [VirtualBox/Install Arch Linux as a guest#Install the Guest Additions](Install_Arch_Linux_as_a_guest.md#install-the-guest-additions).

## Extension pack

The *Oracle VM VirtualBox Extension Pack* provides [additional features](https://www.virtualbox.org/manual/ch01.html#intro-installing) and is released under a non-free license **only available for personal use**. To install it, the [virtualbox-ext-oracle](https://aur.archlinux.org/packages/virtualbox-ext-oracle/) (AUR) package is available, and a prebuilt version can be found in the [seblu](https://wiki.archlinux.org/title/Unofficial_user_repositories#seblu) repository.

If you prefer to use the traditional and manual way: download the extension pack manually and install it via the GUI (*File > Tools > Extension Pack Manager*) or via `VBoxManage extpack install <.vbox-extpack>`, make sure you have a toolkit like [Polkit](../Polkit.md) to grant privileged access to VirtualBox. The installation of extension pack [requires root access](https://www.virtualbox.org/ticket/8473).

You can also install the [extension pack](https://www.virtualbox.org/wiki/Downloads) without using Polkit via the following command:

```
# vboxmanage extpack install path-to-extension-pack
```

One of the non-free extension pack features is support for the Remote Desktop Protocol (RDP). This part of functionality can also be obtained with the open source *VNC Extension Pack*, by installing the [virtualbox-ext-vnc](https://archlinux.org/packages/?name=virtualbox-ext-vnc) package.

## Front-ends

VirtualBox comes with four front-ends:

- If you want to use VirtualBox with the regular GUI, use `VirtualBox`.
- If you want to launch and manage your virtual machines from the command-line, use the `VBoxSDL` command, which only provides a plain window for the virtual machine without any overlays.
- If you want to use VirtualBox without running any GUI (e.g. on a server), use the `VBoxHeadless` command. With the VRDP extension you can still remotely access the displays of your virtual machines.
- If you want to remotely manage virtual machines, the *VirtualBox web service* (`vboxwebsrv`) provides the server side backend. It can be used with [RemoteBox](../RemoteBox.md) (GUI) or [phpVirtualBox](../PhpVirtualBox.md) (WebUI).

Refer to the [VirtualBox manual](https://www.virtualbox.org/manual) to learn how to create virtual machines.

> **Warning:** If you intend to store virtual disk images on a [Btrfs](../Btrfs.md) file system, before creating any images, you should consider disabling [copy-on-write](../Btrfs/configuring-the-file-system.md#copy-on-write-cow) for the destination directory of these images.

A security feature in Wayland (i.e. when using GDM) disallows VirtualBox to grab all keyboard input. This is annoying when you want to pass window manager shortcuts to your guest operating system. It can be bypassed by whitelisting VirtualBox:

```
$ gsettings get org.gnome.mutter.wayland xwayland-grab-access-rules
$ gsettings set org.gnome.mutter.wayland xwayland-grab-access-rules "['VirtualBox Machine']"
```

The first command will show if any other applications are already whitelisted. If so, add *VirtualBox Machine* to that list, rather than having it as the only one.
