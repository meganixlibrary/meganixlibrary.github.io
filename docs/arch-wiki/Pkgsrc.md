---
title: "Pkgsrc"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Pkgsrc"
license: "GFDL-1.3-or-later"
categories: ["Package manager"]
revision: 859684
updated: "2026-01-01"
---

# Pkgsrc

**Related articles**

- [Pacman](https://wiki.archlinux.org/title/Pacman)
- [Arch build system](https://wiki.archlinux.org/title/Arch_build_system)

[Pkgsrc](https://pkgsrc.org) is a cross-platform package manager. It originates from [NetBSD](https://en.wikipedia.org/wiki/NetBSD) and it has support for GNU/Linux and many other UNIX-like operating systems.

## Installation

> **Note:** *Pkgsrc* is not the [official package manager](https://wiki.archlinux.org/title/Pacman) of Arch Linux and it's not officially supported by Arch Linux developers.

Next we will install Pkgsrc package manager. First, you need to fetch the Pkgsrc tree. There are a few ways we can do this, and the choice is yours.

1. You can manually use [CVS](Concurrent_Versions_System.md) or [Git](Git.md) to clone the Pkgsrc tree from source control.
2. You can manually download a snapshot of the Pkgsrc tree, or
3. You can install the [netbsd-pkgsrc](https://aur.archlinux.org/packages/netbsd-pkgsrc/) (AUR) package from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), which automatically fetches the latest quarterly snapshot of the Pkgsrc tree.

If you lack [root](Users_and_groups.md#overview) rights on the system you use, you may wish to use an alternative method to fetch the Pkgsrc tree and do an unprivileged bootstrap of Pkgsrc under your home directory. Please refer to the [official Pkgsrc documentation](https://www.netbsd.org/docs/pkgsrc/platforms.html) for details on how to do an unprivileged installation.

Instead, we are here going to choose to use the relevant package from the AUR, which requires root rights.

## Installing Pkgsrc

First install the [netbsd-pkgsrc](https://aur.archlinux.org/packages/netbsd-pkgsrc/) (AUR) package from the AUR. After the package is installed, you need to follow the instructions that were printed by [makepkg](https://wiki.archlinux.org/title/Makepkg) utility. In short, you need to do the following steps as root user to bootstrap Pkgsrc.

We need to first navigate to the directory that contains the Pkgsrc tree.

```
# cd /usr/pkgsrc/bootstrap
```

Then we will remove the leftover files from the previous version of the Pkgsrc bootstrap (if they exists).

```
# rm -ri work
```

Finally, we will bootstrap the Pkgsrc by running the script as root user. This will install binaries and other required files under `/usr/pkg` prefix. Note that the Pkgsrc package definitions are located under `/usr/pkgsrc` directory.

```
# ./bootstrap --prefix /usr/pkg
```

After the bootstrap script was executed successfully, you should make sure that the Pkgsrc's `/pkg/bin` and `/pkg/sbin` directories are added to your [PATH](Environment_variables.md#examples) environment variable. The AUR package should do this automatically. But to have the changes take effect immediately, you may need to reopen your terminal or re-login to your TTY session (sourcing `/etc/profile` should also help).

## Installing packages with Pkgsrc

> **Note:** *bmake* is the NetBSD version of the *make* utility. It supports different command-line options than the *make* from the GNU project.

Let's use the `shells/tcsh` package as an example. We need to first navigate to the directory that contains the Pkgsrc tree.

```
# cd /usr/pkgsrc
```

Next we will find the directory that contains the desired package.

```
# cd shells/tcsh
```

Then We will execute the *install* target of the makefile as root user.

```
# bmake install
```

Now [tcsh](Command-line_shell.md) should be installed from Pkgsrc, and the program may be used normally.

## Uninstall Pkgsrc

To uninstall Pkgsrc, you can simply uninstall the AUR package. To remove the binaries that you have installed with Pkgsrc package manager, you need to manually remove the `/usr/pkgsrc` directory as well.

## See also

- [The Pkgsrc Guide](https://www.netbsd.org/docs/pkgsrc/)
- [The Pkgsrc docs for installing it manually](https://www.netbsd.org/docs/pkgsrc/platforms.html)
- [NetBSD Wiki - How to use Pkgsrc on Linux](https://wiki.netbsd.org/pkgsrc/how_to_use_pkgsrc_on_linux/)
- [github.com/NetBSD/pkgsrc - GitHub mirror of Pkgsrc tree](https://github.com/NetBSD/pkgsrc)
- [pkgsrc.se - A convenient web interface to Pkgsrc tree](https://www.pkgsrc.se)
