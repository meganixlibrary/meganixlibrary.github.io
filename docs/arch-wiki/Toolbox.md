---
title: "Toolbox"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Toolbox"
license: "GFDL-1.3-or-later"
categories: ["Virtualization", "Sandboxing"]
revision: 832750
updated: "2025-04-26"
---

# Toolbox

**Related articles**

- [Linux Containers](Linux_Containers.md)
- [Podman](Podman.md)
- [Buildah](Buildah.md)
- [Distrobox](Distrobox.md)

Toolbox is a tool that allows you to create and run containers that seamlessly integrate with the rest of the operating system by providing access to the user's home directory, the Wayland and X11 sockets, networking (including Avahi), removable devices (like USB sticks), systemd journal, SSH agent, D-Bus, ulimits, /dev and the udev database, etc.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [toolbox](https://archlinux.org/packages/?name=toolbox) package.

Note that [podman](https://archlinux.org/packages/?name=podman) is installed as a dependency of Toolbox. By default it is only possible to run Podman containers as root. See [Podman#Rootless Podman](Podman.md#rootless-podman) to set up running containers as a non-root user. In general, if you are having issues with Toolbox, make sure your issues are not with Podman first.

If you want to build your own toolbox-compatible images, install [buildah](https://archlinux.org/packages/?name=buildah) as well.

### Fedora Containers

You can create a Fedora 35 toolbox with the following:

```
$ toolbox create -d fedora -r 35
```

Once that's done, you can enter the toolbox with:

```
$ toolbox enter fedora-toolbox-35
```

### Arch Containers

You can create an Arch Linux toolbox with the following:

```
$ toolbox create
```

This will create a container named *arch-linux-latest*.

Once that's done, you should be able to enter the toolbox with:

```
$ toolbox enter
```

## Troubleshooting

### Error: failed to start container (rootless containers)

You may not be able to enter rootless containers if [virtualbox](https://archlinux.org/packages/?name=virtualbox) is installed due to strict permissions in */dev/vboxusb* and toolbox trying to stat vboxusb.

To fix this, change */dev/vboxusb* permissions from 750 to 755:

```
# chmod -R 755 /dev/vboxusb
```

### X11 applications not starting

When attempting to run an X11 application from within the toolbox, you may get the following error:

```
Authorization required, but no authorization protocol specified
Error: Can't open display: :0
```

To fix this, you can use [xorg-xauth](https://archlinux.org/packages/?name=xorg-xauth) (on your host machine) to give your container permission to communicate with X11. Run the following, or add it to [Xinit#xinitrc](Xinit.md#xinitrc):

```
$ xauth add "toolbox/unix$DISPLAY" . "$(xauth list | grep "^$(hostnamectl hostname)/unix$DISPLAY\s*MIT-MAGIC-COOKIE-1\s*" | awk '{print $3}')"
```

Alternatively, run:

```
$ xauth nlist | sed -e 's/^..../ffff/' | xauth nmerge -
```

## See also

- [Official website](https://containertoolbx.org/)
- [Github repo](https://github.com/containers/toolbox)
- [Fedora Silverblue documentation](https://docs.fedoraproject.org/en-US/fedora-silverblue/toolbox/)
- [toolbx-images](https://github.com/toolbx-images/images) - Community maintained container images to use with Toolbox, with pre-built images available via quay.io
- [duhdugg's custom toolboxes](https://github.com/duhdugg/custom-toolboxes) - a set of custom scripts to build toolbox containers using a directory structure that makes them simple to modify
