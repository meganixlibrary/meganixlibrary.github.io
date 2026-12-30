---
title: "General recommendations"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/General_recommendations"
license: "GFDL-1.3-or-later"
categories: ["System administration"]
revision: 887153
updated: "2026-10-07"
---

# General recommendations

**Related articles**

- [Frequently asked questions](https://wiki.archlinux.org/title/Frequently_asked_questions)
- [List of applications](List_of_applications.md)
- [System maintenance](System_maintenance.md)

This document is an annotated index of popular articles and important information for improving and adding functionalities to the installed Arch system. Readers are assumed to have read and followed the [Installation guide](https://wiki.archlinux.org/title/Installation_guide) to obtain a basic Arch Linux installation. Having read and understood the concepts explained in [#System administration](General_recommendations.md#system-administration) and [#Package management](General_recommendations.md#package-management) is *required* for following the other sections of this page and the other articles in the wiki.

## System administration

This section deals with administrative tasks and system management. See [Core utilities](Core_utilities.md) and [Category:System administration](Category/System_administration.md) for more.

### Users and groups

A new installation leaves you with only the [superuser](https://en.wikipedia.org/wiki/Superuser) account, better known as "root". Logging in as root for prolonged periods of time, possibly even exposing it via [SSH](Secure_Shell.md) on a server, [is insecure](https://apple.stackexchange.com/questions/192365/is-it-ok-to-use-the-root-user-as-a-normal-user/192422#192422). Instead, you should create and use unprivileged user account(s) for most tasks, only using the root account for system administration. See [Users and groups#User management](Users_and_groups.md#user-management) for details.

Users and groups are a mechanism for *access control*; administrators may fine-tune group membership and ownership to grant or deny users and services access to system resources. Read the [Users and groups](Users_and_groups.md) article for details and potential security risks.

### Security

Read [Security](Security.md) for recommendations and best practices on hardening the system.

For a list of applications to allow running commands or starting an interactive shell as another user (e.g. root), see [List of applications/Security#Privilege elevation](List_of_applications/Security.md#privilege-elevation). For graphical equivalents (and how to avoid them), see [Privilege elevation for graphical applications](Privilege_elevation_for_graphical_applications.md).

> **Tip:** More fine-grained privilege elevation is provided by [polkit](Polkit.md), which requires additional setup for graphical environments.

### Service management

Arch Linux uses [systemd](Systemd.md) as the [init](Init.md) process, which is a system and service manager for Linux. For maintaining your Arch Linux installation, it is a good idea to learn the basics about it.

Interaction with *systemd* is done through the *systemctl* command. See [systemd#Basic systemctl usage](Systemd.md#basic-systemctl-usage) for more information.

A logging system is also provided, with the command *journalctl*. See [journal](Systemd/Journal.md) for more information.

### System maintenance

Arch is a rolling release system and has rapid package turnover, so users have to take some time to do [system maintenance](System_maintenance.md).

## Package management

This section contains helpful information related to package management. See [FAQ#Package management](https://wiki.archlinux.org/title/Frequently_asked_questions#Package_management) and [Category:Package management](Category/Package_management.md) for more.

> **Note:** It is imperative to keep up to date with changes in Arch Linux that require manual intervention **before** upgrading your system. Subscribe to the [arch-announce mailing list](https://lists.archlinux.org/mailman3/lists/arch-announce.lists.archlinux.org/) or the [recent news RSS feed](https://archlinux.org/feeds/news/). Alternatively, check the front page [Arch news](https://archlinux.org/) every time before you update.

### pacman

[pacman](https://wiki.archlinux.org/title/Pacman) is the Arch Linux *pac*kage *man*ager: it is highly encouraged to become familiar with it before reading any other articles.

For long term handling of cached packages, see [pacman#Cleaning the package cache](https://wiki.archlinux.org/title/Pacman#Cleaning_the_package_cache).

See [pacman/Tips and tricks](https://wiki.archlinux.org/title/Pacman/Tips_and_tricks) for suggestions on how to improve your interaction with *pacman* and package management in general.

### Repositories

See the [Official repositories](https://wiki.archlinux.org/title/Official_repositories) article for details about the purpose of each officially maintained repository.

If you plan on using 32-bit applications, you will want to enable the [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) repository.

The [Unofficial user repositories](https://wiki.archlinux.org/title/Unofficial_user_repositories) article lists several other unsupported repositories.

You may consider installing the [pkgstats](https://wiki.archlinux.org/title/Pkgstats) service.

### Mirrors

Visit the [Mirrors](https://wiki.archlinux.org/title/Mirrors) article for steps on taking full advantage of using the fastest and most up to date mirrors of the official repositories. As explained in the article, a particularly good advice is to routinely check the [Mirror Status](https://archlinux.org/mirrors/status/) page for a list of mirrors that have been recently synced. This can be automated with [Reflector](https://wiki.archlinux.org/title/Reflector).

### Arch Build System

*Ports* is a system initially used by BSD distributions consisting of build scripts that reside in a directory tree on the local system. Simply put, each port contains a script within a directory intuitively named after the installable third-party application.

The [Arch build system](https://wiki.archlinux.org/title/Arch_build_system) offers the same functionality by providing build scripts called [PKGBUILDs](https://wiki.archlinux.org/title/PKGBUILD), which are populated with information for a given piece of software: integrity hashes, project URL, version, license and build instructions. These PKGBUILDs are parsed by [makepkg](https://wiki.archlinux.org/title/Makepkg), the actual program that generates packages that are cleanly manageable by *pacman*.

Every package in the repositories along with those present in the AUR are subject to recompilation with *makepkg*.

### Arch User Repository

While the Arch Build System allows the ability of building software available in the official repositories, the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) (AUR) is the equivalent for user submitted packages. It is an unsupported repository of build scripts accessible through the [web interface](https://aur.archlinux.org/) or through the [Aurweb RPC interface](https://wiki.archlinux.org/title/Aurweb_RPC_interface).

## Booting

This section contains information pertaining to the boot process. An overview of the Arch boot process can be found at [Arch boot process](Arch_boot_process.md). See [Category:Boot process](Category/Boot_process.md) for more.

### Hardware auto-recognition

Hardware should be auto-detected by [udev](Udev.md) during the boot process by default. A potential improvement in boot time can be achieved by disabling module auto-loading and specifying required modules manually, as described in [Kernel modules](Kernel_module.md). Additionally, [Xorg](Xorg.md) should be able to auto-detect required drivers using `udev`, but users have the option to configure the X server manually too.

### Microcode

Processors may have [faulty behaviour](https://www.anandtech.com/show/8376/intel-disables-tsx-instructions-erratum-found-in-haswell-haswelleep-broadwelly), which the kernel can correct by updating the *microcode* on startup. See [Microcode](Microcode.md) for details.

### Retaining boot messages

Once the login prompt appears, the messages from boot are cleared, leaving users unable to gather feedback from them. [Disable clearing of boot messages](Getty.md#have-boot-messages-stay-on-tty1) to overcome this limitation.

### Num Lock activation

[Num Lock](https://en.wikipedia.org/wiki/Num_Lock) is a toggle key found in most keyboards. For activating Num Lock's number key-assignment during startup, see [Activating numlock on bootup](Activating_numlock_on_bootup.md).

## Graphical user interface

This section provides orientation for users wishing to run graphical applications on their system. See [Category:Graphical user interfaces](Category/Graphical_user_interfaces.md) for additional resources.

The core component of a graphical user interface is a [display server](List_of_applications/Other/display-servers.md), which coordinates the input and output of its clients to and from the rest of the operating system, the hardware, and each other. The display server and/or its clients may require installing an [appropriate GPU driver](Graphics_processing_unit.md#installation) to accelerate rendering and other graphics operations. Although the display server provides the basic framework for building a graphical environment, additional components may be considered necessary for a complete user experience.

### Desktop environments

[Desktop environments](Desktop_environment.md) such as [KDE Plasma](KDE/installation.md#plasma), [GNOME](GNOME.md), [COSMIC](COSMIC.md), [Xfce](Xfce.md), [Cinnamon](Cinnamon.md), [LXDE](LXDE.md), bundle together a wide range of well-integrated applications, such as a window manager or compositor, panel/taskbar, file manager, terminal emulator, text editor, icons, and other utilities. Users with less experience may wish to install a desktop environment for a more familiar environment. See [Category:Desktop environments](Category/Desktop_environments.md) for additional resources.

### Window managers or compositors

A full-fledged desktop environment provides a complete and consistent graphical user interface, but tends to consume a good amount of system resources. Users seeking to maximize performance or otherwise simplify their environment may opt to install a [window manager](Window_manager.md) or [compositor](Wayland.md#compositors) alone and hand-pick desired extras. Using [Xorg](Xorg.md), most desktop environments allow to use of an alternative window manager as well. [Dynamic](Category/Dynamic_window_managers.md), [stacking](Category/Stacking_window_managers.md), and [tiling](Category/Tiling_window_managers.md) window managers differ in their handling of window placement.

### Display manager

Most desktop environments include a [display manager](Display_manager.md) for automatically starting the graphical environment and managing user logins. Users without a desktop environment can install one separately. Alternatively you may [start X at login](Xinit.md#autostart-x-at-login) as a simple alternative to a display manager.

### User directories

Well-known user directories like Downloads or Music are created by the `xdg-user-dirs-update.service` user service, that is provided by [xdg-user-dirs](https://archlinux.org/packages/?name=xdg-user-dirs) and enabled by default upon install. If your desktop environment or window manager does not pull in the package, you can [install](Help/Reading.md#installation-of-packages) it and run `xdg-user-dirs-update` manually as per [XDG user directories#Creating default directories](XDG_user_directories.md#creating-default-directories).

## Power management

This section may be of use to laptop owners or users otherwise seeking power management controls. See [Category:Power management](Category/Power_management.md) for more.

See [Power management](Power_management.md) for more general overview.

### ACPI events

Users can configure how the system reacts to ACPI events such as pressing the power button or closing a laptop's lid. For the recommended method using [systemd](Systemd.md), see [Power management#ACPI events](Power_management.md#acpi-events). For the old method, see [acpid](Acpid.md).

### CPU frequency scaling

Modern processors can decrease their frequency and voltage to reduce heat and power consumption. Less heat leads to more quiet system and prolongs the life of hardware. See [CPU frequency scaling](CPU_frequency_scaling.md) for details.

### Laptops

For articles related to portable computing along with model-specific installation guides, please see [Category:Laptops](Category/Laptops.md). For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

### Suspend and hibernate

See the main article: [Power management/Suspend and hibernate](Power_management/Suspend_and_hibernate.md).

## Multimedia

[Category:Multimedia](Category/Multimedia.md) includes additional resources.

### Sound system

[ALSA](Advanced_Linux_Sound_Architecture.md) is a kernel [sound system](Sound_system.md) that should work out the box (it just needs to be [unmuted](Advanced_Linux_Sound_Architecture.md#unmuting-the-channels)). [Sound servers](Sound_system.md#sound-servers) such as [PipeWire](PipeWire.md) and [PulseAudio](PulseAudio.md) can offer additional features and support more complex audio configuration.

See [Professional audio](Professional_audio.md) for advanced audio requirements.

## Networking

This section is confined to small networking procedures. See [Network configuration](Network_configuration.md) for a full configuration guide and [Category:Networking](Category/Networking.md) for related articles.

### DNS security

For better security while browsing the web, paying online, connecting to [SSH](Secure_Shell.md) services and similar tasks consider using [DNSSEC](DNSSEC.md)-enabled [DNS resolver](Domain_name_resolution.md#dns-servers) that can validate signed [DNS](https://en.wikipedia.org/wiki/Domain_Name_System) records, and an encrypted protocol such as [DNS over TLS](https://en.wikipedia.org/wiki/DNS_over_TLS), [DNS over HTTPS](https://en.wikipedia.org/wiki/DNS_over_HTTPS) or [DNSCrypt](https://en.wikipedia.org/wiki/DNSCrypt). See [Domain name resolution](Domain_name_resolution.md) for details.

### Setting up a firewall

A firewall can provide an extra layer of protection on top of the Linux networking stack. While the stock Arch kernel is capable of using [Netfilter](https://en.wikipedia.org/wiki/Netfilter)'s [nftables](Nftables.md) (and its predecessor [iptables](Iptables.md)), neither are enabled by default. It is highly recommended to set up some form of firewall. See [Category:Firewalls](Category/Firewalls.md) for available guides.

### Network shares

To share files among the machines in a network, follow the [NFS](NFS.md) or the [SSHFS](SSHFS.md) article.

Use [Samba](Samba.md) to join a Windows network. To configure the machine to use Active Directory for authentication, read [Active Directory integration](Active_Directory_integration.md).

See also [Category:Network sharing](Category/Network_sharing.md).

## Input devices

This section contains popular input device configuration tips. See [Category:Input devices](Category/Input_devices.md) for more.

### Keyboard layouts

Non-English or otherwise non-standard keyboards may not function as expected by default. The necessary steps to configure the keymap are different for virtual console and [Xorg](Xorg.md), they are described in [Keyboard configuration in console](Linux_console/Keyboard_configuration.md) and [Keyboard configuration in Xorg](Xorg/Keyboard_configuration.md) respectively.

### Mouse buttons

Owners of advanced or unusual mice may find that not all mouse buttons are recognized by default, or may wish to assign different actions for extra buttons. Instructions can be found in [Mouse buttons](Mouse_buttons.md).

### Laptop touchpads

Many laptops use [Synaptics](https://en.wikipedia.org/wiki/Synaptics) or [ALPS](https://en.wikipedia.org/wiki/Alps_Electric) "touchpad" pointing devices. For these, and several other touchpad models, you can use either the Synaptics input driver or libinput; see [Touchpad Synaptics](Touchpad_Synaptics.md) and [libinput](Libinput.md) for installation and configuration details.

### TrackPoints

See the [TrackPoint](TrackPoint.md) article to configure your TrackPoint device.

## Optimization

This section aims to summarize tweaks, tools and available options useful to improve system and application performance.

### Benchmarking

[Benchmarking](Benchmarking.md) is the act of measuring performance and comparing the results to another system's results or a widely accepted standard through a unified procedure.

### Improving performance

The [Improving performance](Improving_performance.md) article gathers information and is a basic rundown about gaining performance in Arch Linux.

### Solid state drives

The [Solid state drive](Solid_state_drive.md) article covers many aspects of solid state drives, including configuring them to maximize their lifetimes, e.g. with [TRIM](Solid_state_drive.md#trim).

## System services

This section relates to [daemons](Systemd.md).

### File index and search

Most distributions have a *locate* command available to be able to quickly search files. Arch Linux provides several alternatives, see [locate](Locate.md) for details.

[Desktop search engines](List_of_applications/Utilities/files.md#file-searching) provide a similar service, while better integrated into [desktop environments](Desktop_environment.md).

### Local mail delivery

A default setup does not provide a way to synchronize mail. A list of mail delivery agents is available in the [Mail server](Mail_server.md) article.

### Printing

[CUPS](CUPS.md) is a standards-based, open source printing system developed by OpenPrinting for Linux. See [Category:Printers](Category/Printers.md) for printer-specific articles.

## Appearance

This section contains frequently-sought "eye candy" tweaks for an aesthetically pleasing Arch experience. See [Category:Eye candy](Category/Eye_candy.md) for more.

### Fonts

You may wish to install a set of TrueType fonts, as only unscalable bitmap fonts are included in a basic Arch system. There are several general-purpose [font families](Fonts.md#families) providing large [Unicode](https://en.wikipedia.org/wiki/Unicode) coverage and even [metric compatibility](Metric-compatible_fonts.md) with fonts from other operating systems.

A plethora of information on the subject can be found in the [Fonts](Fonts.md) and [Font configuration](Font_configuration.md) articles.

If spending a significant amount of time working from the virtual console (i.e. outside an X server), users may wish to change the console font to improve readability; see [Linux console#Fonts](Linux_console.md#fonts).

### GTK and Qt themes

A big part of the applications with a graphical interface for Linux systems are based on the [GTK](GTK.md) or the [Qt](Qt.md) toolkits. See those articles and [Uniform look for Qt and GTK applications](Uniform_look_for_Qt_and_GTK_applications.md) for ideas to improve the appearance of your installed programs and adapt it to your liking.

## Console improvements

This section applies to small modifications that improve console programs' practicality. See [Category:Command-line shells](Category/Command-line_shells.md) for more.

### Tab-completion enhancements

It is recommended to properly set up extended [tab completion](https://en.wikipedia.org/wiki/Command-line_completion) right away, as instructed in the article of your chosen [shell](Command-line_shell.md).

### Aliases

Aliasing a command, or a group thereof, is a way of saving time when using the console. This is especially helpful for repetitive tasks that do not need significant alteration to their parameters between executions. Common time-saving aliases can be found in [Bash#Aliases](Bash.md#aliases), which are easily portable to [zsh](Zsh.md) as well.

### Alternative shells

[Bash](Bash.md) is the shell installed by default in an Arch system. The live installation media, however, uses [zsh](Zsh.md) with the [grml-zsh-config](https://archlinux.org/packages/?name=grml-zsh-config) addon package. See [Command-line shell#List of shells](Command-line_shell.md#list-of-shells) for more alternatives.

### Bash additions

A list of miscellaneous Bash settings, history search and [Readline](Readline.md) macros is available in [Bash#Tips and tricks](Bash.md#tips-and-tricks).

### Colored output

This section is covered in [Color output in console](Color_output_in_console.md).

### Compressed files

Compressed files, or archives, are frequently encountered on a GNU/Linux system. [Tar](Archiving_and_compression.md) is one of the most commonly used archiving tools, and users should be familiar with its syntax (Arch Linux packages, for example, are simply [zstd](https://archlinux.org/packages/?name=zstd) compressed tarballs). See [Archiving and compression](Archiving_and_compression.md).

### Console prompt

The console prompt (`PS1`) can be customized to a great extent. See [Bash/Prompt customization](Bash/Prompt_customization.md) or [Zsh#Prompts](Zsh.md#prompts) if using Bash or Zsh, respectively.

### Emacs shell

Emacs is known for featuring options beyond the duties of regular text editing, one of these being a full shell replacement. Consult [Emacs#Colored output issues](Emacs.md#colored-output-issues) for a fix regarding garbled characters that may result from enabling colored output.

### Mouse support

Using a mouse with the console for copy-paste operations can be preferred over [GNU Screen](GNU_Screen.md)'s traditional copy mode. Refer to [General purpose mouse](General_purpose_mouse.md) for comprehensive directions. Note that you can already do this in [terminal emulators](List_of_applications/Utilities/terminal.md#terminal-emulators) with the [clipboard](Clipboard.md).

### Session management

Using terminal multiplexers like [tmux](Tmux.md) or [GNU Screen](GNU_Screen.md), programs may be run under sessions composed of tabs and panes that can be detached at will, so when the user either kills the terminal emulator, terminates [X](Xorg.md), or logs off, the programs associated with the session will continue to run in the background as long as the terminal multiplexer server is active. Interacting with the programs requires reattaching to the session.
