# Elsewhere: linked, not copied

Places worth knowing that are not in `docs/`. Each line says what the place is good for, and why it is not copied.
The same list for a program: [elsewhere.json](elsewhere.json).

## Search services and live data

They answer from data that changes every day. A copy would be out of date at once.

- [GitHub code search for Nix files](https://github.com/search?type=code&q=lang%3Anix): Shows how other people's configurations use an option or a package: often the fastest way to a working example. Not copied: A search service that needs a GitHub account; the code belongs to its many authors.
- [Home Manager option search](https://home-manager-options.extranix.com): Search over the options of Home Manager, per release. Not copied: A search service run by a third party. The options are in the library as home-manager-options.
- [Hydra](https://hydra.nixos.org): The build farm of NixOS: whether a package was built for a channel, and the build log when it failed. Not copied: Live build data.
- [NixOS channel status](https://status.nixos.org): The age and commit of every channel, and whether a channel is held back by a failing build. Not copied: A live status page.
- [NixOS Discourse](https://discourse.nixos.org): The forum of the NixOS community: announcements, notices of breaking changes, and worked-out answers to practical questions. Search it for the exact error message. Not copied: A live forum with posts by thousands of people, not a repository or an official download.
- [NixOS Search](https://search.nixos.org): Finds packages, NixOS options and flakes per channel, and shows the file that declares an option. Not copied: A search service. The options and packages of the pinned release are in the library as nixos-options and nixpkgs-packages.
- [Nixpkgs issues and pull requests](https://github.com/NixOS/nixpkgs/issues): Where to see whether a build failure or a regression is known, and which pull request fixes it. Not copied: Live data, out of date within hours.
- [Nixpkgs pull request tracker](https://nixpk.gs/pr-tracker.html): Shows which channels a merged Nixpkgs pull request has reached, so you know when a fix arrives in yours. Not copied: A live service.
- [Noogle](https://noogle.dev): Finds Nix functions (builtins, lib, helpers in pkgs) by name or by type, with examples and a link to the source. Not copied: A search service, made from the comments in the source of Nixpkgs and Nix.

## Other versions, languages and parts of what is in the library

The library holds one version of each source, in English, and of a very large source the parts a NixOS user needs.

- [btrfs-progs release notes and contributor statistics](https://btrfs.readthedocs.io/en/latest/CHANGES.html): The changes of every btrfs-progs release, and a page of statistics about contributors. Not copied: Release notes of the tools in more than 150 small sections, and a page of pictures: left out of btrfs-docs.
- [Hyprland wiki, newest version](https://wiki.hypr.land/): The wiki for the newest Hyprland release and for the development version. Not copied: The library has the wiki for the Hyprland of the pinned NixOS release; options of a newer version don't work on it.
- [Nix Reference Manual, other versions](https://nix.dev/reference/nix-manual): The Nix manual for the latest release, the development version and the Nix of other NixOS releases. Not copied: The library holds one version: the Nix of the pinned NixOS release.
- [NixOS & Flakes Book, Chinese edition](https://nixos-and-flakes.thiscute.world/zh/): The same book in Chinese, the language it was first written in. Not copied: The library is English only.
- [The Linux kernel documentation, other parts](https://www.kernel.org/doc/html/v6.18/): Driver, subsystem and developer documentation of the kernel, and the descriptions of /sys in Documentation/ABI. Not copied: The library has the administrator's guide, power management and file systems. The rest is very large and mostly for kernel developers.

## References that only exist as built output

Made by a build from source code, so there is no text in a repository to copy.

- [Flatpak command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html): The manual pages of the flatpak command (flatpak install, flatpak run, flatpak override and the rest) and of its file formats. Not copied: Upstream's build generates it from the flatpak repository, which is not among the sources and whose licence was not examined.
- [flatpak-builder command reference](https://docs.flatpak.org/en/latest/flatpak-builder-command-reference.html): The manual pages of flatpak-builder and of its manifest format. Not copied: Upstream's build generates it from the flatpak-builder repository, whose licence was not examined.
- [libflatpak API reference](https://docs.flatpak.org/en/latest/libflatpak-api-reference.html): The programming interface of libflatpak. Not copied: Upstream's build generates it from the source code of flatpak, whose licence was not examined.
- [Nix C API and internal API documentation](https://hydra.nixos.org/job/nix/master/external-api-docs/latest/download-by-type/doc/external-api-docs): Reference of the C API of Nix and of its C++ internals, generated by Doxygen from the source code. Not copied: It exists only as generated HTML on the build server, for the development version.
- [NixOS-WSL: options](https://nix-community.github.io/NixOS-WSL/options.html): The wsl.* options of NixOS-WSL. Not copied: Made by a Nix build from the module sources. The other pages are in the library as nixos-wsl.
- [Nixvim: options and plugins](https://nix-community.github.io/nixvim/): Every option of Nixvim and of each plugin module. Not copied: Made by a Nix build from the module sources. The guides are in the library as nixvim.
- [Stylix: options per target](https://nix-community.github.io/stylix/): The options of Stylix for NixOS and Home Manager, and what each supported program gets from it. Not copied: Made by a Nix build from the module sources. The user guide is in the library as stylix.
- [systemd.directives(7) and systemd.index(7)](https://www.freedesktop.org/software/systemd/man/262/systemd.directives.html): The index of every systemd setting and option, with the manual page that explains it. Not copied: Upstream's build generates these two pages, so they are not in the files the library reads. A search over systemd-man finds the same.
- [uwsm manual pages](https://github.com/Vladimir-csp/uwsm/tree/master/man): uwsm(1), uwsm-app(1), uwsm-plugins(3), uuctl(1), fumon(1) and ttyautolock(1): every subcommand and variable. Not copied: Written in scdoc, two of them with placeholders that the build fills in. With uwsm installed, read them with man.
- [XDG Desktop Portal documentation](https://flatpak.github.io/xdg-desktop-portal/docs/): The portal interfaces that sandboxed applications use: file chooser, screen sharing, notifications and so on. Not copied: A site built from the xdg-desktop-portal repository, which is not among the sources of the library.

## Documentation whose licence doesn't allow a copy here

No licence, an unclear one, or one with a limit this collection doesn't take on.

- [flake.parts](https://flake.parts): The documentation of flake-parts beyond its README: the guides, and the options of flake-parts and of the modules other projects publish for it. Not copied: No licence: the repository of the site has no licence file. The README and change log of flake-parts are in the library as flake-parts.
- [NixOS Wiki: PGP](https://wiki.nixos.org/wiki/PGP): Using GnuPG on NixOS: the agent, pinentry, smart cards and signing. Not copied: The wiki's text is MIT, but the page holds long quotations from Wikipedia, whose text is CC BY-SA.
- [NixOS Wiki: Uninterruptible power supply](https://wiki.nixos.org/wiki/Uninterruptible_power_supply): Setting up Network UPS Tools (NUT) on NixOS so that the computer shuts down safely when the power fails. Not copied: The wiki's text is MIT, but the page says that it is mostly adapted from the book NUT ConfigExamples, and it quotes Wikipedia.
- [NixOS Wiki: WireGuard](https://wiki.nixos.org/wiki/WireGuard): Setting up WireGuard on NixOS as server and as client, with wg-quick, systemd-networkd and NetworkManager. Not copied: The wiki's text is MIT, but the page says that one of its sections is adapted from the ArchWiki, whose text has the GNU Free Documentation License.
- [nixos-facter](https://github.com/nix-community/nixos-facter): Hardware reports for NixOS that take the place of the generated hardware-configuration.nix; often used with nixos-anywhere and disko. Not copied: Two licences are stated, the GPL in the repository's licence file and CC BY-SA 4.0 on its site, and it isn't clear which one covers the documentation.
- [Quickshell documentation](https://quickshell.org): Guide and type reference for Quickshell, the QML toolkit for bars, widgets and lock screens on Wayland. Not copied: No licence: the documentation repository has no licence file and its README names none.
- [Sway wiki](https://github.com/swaywm/sway/wiki): Setting up Sway: moving over from i3, inputs and outputs, running programs under Wayland, useful add-ons. Not copied: No licence: the wiki's repository has no licence file and its pages state none.
- [Waybar wiki](https://github.com/Alexays/Waybar/wiki): Every Waybar module with its options, format strings and CSS classes, plus example configurations and styling. Not copied: No licence: the wiki's repository has no licence file and its pages state none.
- [Zero to Nix](https://zero-to-nix.com): A first guide to Nix and flakes from Determinate Systems: a quick start in steps, and short pages that each explain one concept. Not copied: Its licence is CC BY-NC-SA 4.0: copies are for non-commercial use only, a limit no source in the library has.

## Documentation that could be copied and isn't yet

The licence allows it. It needs a converter that hasn't been written.

- [Colmena manual](https://colmena.cli.rs/stable): Deploying many NixOS machines from one configuration: tutorial, secrets, tags, remote builds, reference of the options. Not copied: Its licence (MIT) allows a copy, but the reference pages and the version numbers in the text are filled in by a build step, so the files in the repository are incomplete.
- [devenv documentation](https://devenv.sh): Developer environments with Nix: getting started, languages, services, processes, containers, and every option of devenv.nix. Not copied: Its licence (Apache-2.0) allows a copy, but the pages are written for a site generator with components of its own and need a converter.

## Hardware projects

Drivers, tools and notes for the computers of one vendor or one kind. They change with every kernel release: read them at the version you install.

- [acer-predator-turbo-and-rgb-keyboard-linux-module](https://github.com/JafarAkhondali/acer-predator-turbo-and-rgb-keyboard-linux-module): Kernel module for Acer Predator and Nitro laptops: turbo mode and the RGB zones of the keyboard. Not copied: Code and notes that follow each kernel release.
- [Asahi Linux](https://asahilinux.org/): Linux on Apple silicon Macs: what works on which model, the installer, how booting works. Not copied: A project site that changes with every release.
- [asus-linux.org](https://asus-linux.org/): Guides and tools for ASUS ROG, TUF and Zenbook laptops: asusctl, supergfxctl, fan curves, keyboard lighting, graphics switching. Not copied: A project site that changes with every release.
- [Chrultrabook documentation](https://docs.chrultrabook.com/): Linux on Chromebooks: firmware, audio, keyboard mapping, and what works on which model. Not copied: A project site that changes with every release.
- [framework-laptop-kmod](https://github.com/DHowett/framework-laptop-kmod): Kernel module for Framework laptops: battery charge limit, LEDs and fan readings from the embedded controller. Not copied: Code and notes that follow each kernel release.
- [Framework: Linux guides](https://github.com/FrameworkComputer/linux-docs): Framework's own guides for Linux on its laptops, for each model and distribution. Not copied: Guides that the vendor rewrites for each model and release; their licence was not examined.
- [hp-omen-linux-module](https://github.com/pelrun/hp-omen-linux-module): Kernel module for HP Omen laptops: keyboard zone lighting and the Omen hotkeys. Not copied: Code and notes that follow each kernel release.
- [Huawei-WMI](https://github.com/aymanbagabas/Huawei-WMI): Kernel driver for Huawei MateBook laptops: battery charge thresholds, function-key lock, microphone LED. Not copied: Code and notes that follow each kernel release.
- [Jovian NixOS](https://github.com/Jovian-Experiments/Jovian-NixOS): NixOS on the Steam Deck: modules for the hardware and for the Steam Deck interface. Not copied: Code and notes that follow each kernel release.
- [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux): Kernel module and tools for Lenovo Legion laptops: fan curves, power modes, battery conservation. Not copied: Code and notes that follow each kernel release.
- [Linux Vendor Firmware Service](https://fwupd.org/): Which devices of which vendor get firmware updates through fwupd. Not copied: A live database.
- [linux-hardware.org](https://linux-hardware.org/): A database of hardware probes: look up a computer or a device and see with which kernel and driver it works. Not copied: A live database of its users' probes.
- [linux-surface](https://github.com/linux-surface/linux-surface): Kernel patches, drivers and a wiki for Microsoft Surface devices: touch, pen, cameras, and what works on which model. Not copied: Code and notes that follow each kernel release.
- [Mobile NixOS](https://github.com/mobile-nixos/mobile-nixos): NixOS on phones and tablets: device support, boot images, installation. Not copied: Code and notes that follow each kernel release.
- [msi-ec](https://github.com/MControlSuite/msi-ec): Kernel module for the embedded controller of MSI laptops: battery charge limit, fan modes, keyboard backlight, webcam switch. Not copied: Code and notes that follow each kernel release.
- [nixos-apple-silicon](https://github.com/nix-community/nixos-apple-silicon): NixOS on Apple silicon Macs: an installer, and the kernel and firmware handling of Asahi Linux as NixOS modules, with a guide. Not copied: Code and notes that follow each kernel release.
- [nixos-hardware: the modules](https://github.com/NixOS/nixos-hardware): What each device profile of NixOS sets: kernel parameters, drivers, workarounds. Not copied: Nix code, not documentation. The README of every device and the list of profiles are in the library as nixos-hardware.
- [nixos-raspberrypi](https://github.com/nvmd/nixos-raspberrypi): NixOS on Raspberry Pi boards with the vendor's kernel, firmware and boot loader, as a flake. Not copied: Code and notes that follow each kernel release.
- [samsung-galaxybook-extras](https://github.com/joshuagrisham/samsung-galaxybook-extras): Platform driver for Samsung Galaxy Book laptops: keyboard backlight, battery charge limit, performance mode. Not copied: Code and notes that follow each kernel release.
- [system76-dkms](https://github.com/pop-os/system76-dkms): Kernel module for System76 laptops: hotkeys, keyboard backlight, fan readings. Not copied: Code and notes that follow each kernel release.
- [t2linux wiki](https://wiki.t2linux.org/): Linux on Intel Macs with the T2 chip: kernel, keyboard, Touch Bar, audio, Wi-Fi firmware, and a guide for each distribution. Not copied: A project site that changes with every release.
- [ThinkWiki](https://www.thinkwiki.org/wiki/ThinkWiki): The wiki for Linux on ThinkPads: what works on each model, component by component. Not copied: A wiki without an official download of its pages.
- [tuxedo-drivers](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers): Kernel modules for TUXEDO laptops: keyboard backlight, fan control, hardware keys, sensors. Not copied: Code and notes that follow each kernel release.
