---
title: "systemd-nspawn(1): Examples"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Examples"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1.md"
---

# systemd-nspawn(1): Examples

**Example 1. Download an Ubuntu TAR image and open a shell in it**

```
# importctl pull-tar -mN https://cloud-images.ubuntu.com/jammy/current/jammy-server-cloudimg-amd64-root.tar.xz
# systemd-nspawn -M jammy-server-cloudimg-amd64-root
```

This downloads and verifies the specified `.tar` image, and then uses systemd-nspawn(1) to open a shell in it.

**Example 2. Build and boot a minimal Fedora distribution in a container**

```
# dnf -y --releasever=44 --installroot=/var/lib/machines/f44 \
      --use-host-config --setopt=install_weak_deps=0 \
      --repo=fedora --repo=updates install \
      passwd dnf fedora-release nano util-linux systemd systemd-networkd
# systemd-nspawn -bD /var/lib/machines/f44
```

(Omit `--use-host-config` when using `dnf` \<= 4.) This installs a minimal Fedora distribution into the directory `/var/lib/machines/f44` and then boots that OS in a namespace container. Because the installation is located underneath the standard `/var/lib/machines/` directory, it is also possible to start the machine using `systemd-nspawn -M f44`.

**Example 3. Spawn a shell in a container of a minimal Debian unstable distribution**

```
# debootstrap unstable ~/debian-tree/
# systemd-nspawn -D ~/debian-tree/
```

This installs a minimal Debian unstable distribution into the directory `~/debian-tree/` and then spawns a shell from this image in a namespace container.

`debootstrap` supports [Debian](https://www.debian.org), and [Ubuntu](https://www.ubuntu.com) out of the box, so the same command can be used to install any of those. For other distributions from the Debian family, a mirror has to be specified, see [debootstrap(8)](http://linux.die.net/man/8/debootstrap).

**Example 4. Boot a minimal [Arch Linux](https://www.archlinux.org) distribution in a container**

```
# pacstrap -c ~/arch-tree/ base
# systemd-nspawn -bD ~/arch-tree/
```

This installs a minimal Arch Linux distribution into the directory `~/arch-tree/` and then boots an OS in a namespace container in it.

**Example 5. Install the [OpenSUSE Tumbleweed](https://software.opensuse.org/distributions/tumbleweed) rolling distribution**

```
# zypper --root=/var/lib/machines/tumbleweed ar -c \
      https://download.opensuse.org/tumbleweed/repo/oss tumbleweed
# zypper --root=/var/lib/machines/tumbleweed refresh
# zypper --root=/var/lib/machines/tumbleweed install --no-recommends \
      systemd shadow zypper openSUSE-release vim
# systemd-nspawn -M tumbleweed passwd root
# systemd-nspawn -M tumbleweed -b
```

**Example 6. Boot into an ephemeral snapshot of the host system**

```
# systemd-nspawn -D / -xb
```

This runs a copy of the host system in a snapshot which is removed immediately when the container exits. All file system changes made during runtime will be lost on shutdown, hence.

**Example 7. Run a container with SELinux sandbox security contexts**

```
# chcon system_u:object_r:svirt_sandbox_file_t:s0:c0,c1 -R /srv/container
# systemd-nspawn -L system_u:object_r:svirt_sandbox_file_t:s0:c0,c1 \
      -Z system_u:system_r:svirt_lxc_net_t:s0:c0,c1 -D /srv/container /bin/sh
```

**Example 8. Run a container with an OSTree deployment**

```
# systemd-nspawn -b -i ~/image.raw \
      --pivot-root=/ostree/deploy/$OS/deploy/$CHECKSUM:/sysroot \
      --bind=+/sysroot/ostree/deploy/$OS/var:/var
```
