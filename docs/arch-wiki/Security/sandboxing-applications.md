---
title: "Security: Sandboxing applications"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Sandboxing_applications"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Sandboxing applications

See also [Wikipedia:Sandbox (computer security)](https://en.wikipedia.org/wiki/Sandbox_%28computer_security%29).

## Firejail

[Firejail](../Firejail.md) is an easy to use tool for sandboxing applications and servers alike. It was originally created for browsers and internet facing applications, but supports a large number of applications by now. To establish a sandboxed environment with a variety of features, it is installed as a suid binary and builds a sandboxed runtime environment for the target application based on black and white lists.

## bubblewrap

[bubblewrap](../Bubblewrap.md) is a sandbox application developed for unprivileged container tools like [Flatpak](../Flatpak.md) with a significantly smaller resource footprint and complexity than Firejail. While it lacks certain features such as file path whitelisting, bubblewrap does offer bind mounts as well as the creation of user/IPC/PID/network/cgroup namespaces and can support both simple and complex sandboxes.

bubblewrap requires unprivileged [user_namespaces(7)](https://man.archlinux.org/man/user_namespaces.7), so for the [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) kernel you will need to enable the `kernel.unprivileged_userns_clone` [sysctl](../Sysctl.md) manually.

[Bubblejail](../Bubblejail.md) sandbox is based on [bubblewrap](../Bubblewrap.md) and provides a resource oriented permission model with a graphical interface to tweak permissions.

## Portable

[Portable](https://github.com/Kraftland/portable) is a sandboxing framework which utilizes [bubblewrap](../Bubblewrap.md) and many other tools to lockdown running applications. It is designed to be simple for packagers and efficient for users, yet cuts off security holes and monitors background processes by default.

See [portable-arch](https://github.com/Kraftland/portable-arch) for a repository of applications sandboxed by portable.

If a sandboxed application does not utilize the Portal file chooser, portable can pass files to the sandbox (by passing `--actions share-files`).

Portable is fully functional on GNOME, while other desktops may lack small amounts of features like advanced background monitoring and ScreenShot portal.

## chroots

Manual [chroot](../Chroot.md) jails can also be constructed to build sandboxed process environments. It is much more limited than other sandboxing technologies; the extent of its sandboxing is file path isolation.

## Linux containers

[Linux Containers](../Linux_Containers.md) are another good option when you need more separation than the other options (short of [full system virtualization](sandboxing-applications.md#full-virtualization-options)) provide. LXC is run on top of the existing kernel in a pseudo-chroot with their own virtual hardware.

## gVisor

The [gVisor](https://gvisor.dev/) project, led by Google, is providing a sandboxing application with a focus on containers following the [OCI initiative](https://opencontainers.org/), such as [Docker](../Docker.md) and [Kubernetes](../Kubernetes.md). It isolates containers and individual applications from the host by intercepting a majority of system calls to the kernel and presenting itself as guest kernel.

A key difference to other intercepting sandboxing projects is that gVisor re-implements system calls in the Go programming language, as described in its [design overview](https://gvisor.dev/docs/architecture_guide/intro/). Details for the list of [re-implemented syscalls support](https://gvisor.dev/docs/user_guide/compatibility/linux/amd64/) can be seen in [git](https://github.com/google/gvisor/blob/master/pkg/sentry/syscalls/linux/linux64.go). For usage examples, limitations and special features see the project [documentation](https://gvisor.dev/docs/).

The application is available as [gvisor-git](https://aur.archlinux.org/packages/gvisor-git/) (AUR) and [gvisor-bin](https://aur.archlinux.org/packages/gvisor-bin/) (AUR).

## Full virtualization options

Using full virtualization options such as [VirtualBox](../VirtualBox.md), [KVM](../KVM.md), [Xen](../Xen.md) or [Qubes OS](https://www.qubes-os.org/) (based on Xen) can also improve isolation and security in the event you plan on running risky applications or browsing dangerous websites.
