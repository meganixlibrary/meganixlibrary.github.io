---
title: "Home Manager options"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/index.html"
license: "MIT"
---

# Home Manager options

All 5,716 options of Home Manager 26.11, from commit `aa0a6b14241f00d344e1a56a9992a61be71b335a`, on 655 pages. The options under `home-manager` are those of its NixOS module: they are set in the NixOS configuration, all others in the Home Manager configuration.

- One page for each group of options that belong together. Everything of a program or a service is on one page: the options of `programs.git` are in `programs/git.md`.
- An option is on the page of the longest start of its name that has a page. Parts of a name such as `<name>` and `*` are not in the path. A page that would be too long keeps its start, and its largest parts are in a folder with its name.
- Every option is a heading of the second level with its full name in backticks, so one search for that line finds it:

  ```sh
  grep -rn '^## `programs.git.enable`$' docs/home-manager-options
  ```
- Under the heading, always in this order: the description, **Type**, **Default**, **Example**, **Related packages**, **Declared in**.

| Options under | Pages | Options | List of the pages |
|---|---|---|---|
| [\_module](_module.md) | 1 | 1 | [list](index/_module-xsession.md#options-under-_module) |
| accounts | 8 | 297 | [list](index/_module-xsession.md#options-under-accounts) |
| [dbus](dbus.md) | 1 | 1 | [list](index/_module-xsession.md#options-under-dbus) |
| [dconf](dconf.md) | 1 | 2 | [list](index/_module-xsession.md#options-under-dconf) |
| [editorconfig](editorconfig.md) | 1 | 2 | [list](index/_module-xsession.md#options-under-editorconfig) |
| [fonts](fonts.md) | 1 | 16 | [list](index/_module-xsession.md#options-under-fonts) |
| [gtk](gtk.md) | 1 | 71 | [list](index/_module-xsession.md#options-under-gtk) |
| [home](home.md) | 1 | 70 | [list](index/_module-xsession.md#options-under-home) |
| [home-manager](home-manager.md) (Options of Home Manager's NixOS module, which are set in the NixOS configuration) | 1 | 12 | [list](index/_module-xsession.md#options-under-home-manager) |
| [i18n](i18n.md) | 1 | 22 | [list](index/_module-xsession.md#options-under-i18n) |
| [launchd](launchd.md) | 1 | 93 | [list](index/_module-xsession.md#options-under-launchd) |
| [lib](lib.md) | 1 | 1 | [list](index/_module-xsession.md#options-under-lib) |
| [manual](manual.md) | 1 | 3 | [list](index/_module-xsession.md#options-under-manual) |
| [meta](meta.md) | 1 | 2 | [list](index/_module-xsession.md#options-under-meta) |
| [news](news.md) | 1 | 1 | [list](index/_module-xsession.md#options-under-news) |
| [nix](nix.md) | 1 | 30 | [list](index/_module-xsession.md#options-under-nix) |
| [nixpkgs](nixpkgs.md) | 1 | 2 | [list](index/_module-xsession.md#options-under-nixpkgs) |
| [pam](pam.md) | 1 | 3 | [list](index/_module-xsession.md#options-under-pam) |
| programs | 437 | 3,390 | [list](index/_module-xsession.md#options-under-programs) |
| [qt](qt.md) | 1 | 15 | [list](index/_module-xsession.md#options-under-qt) |
| services | 176 | 1,073 | [list](index/_module-xsession.md#options-under-services) |
| [specialisation](specialisation.md) | 1 | 2 | [list](index/_module-xsession.md#options-under-specialisation) |
| [sshAuthSock](sshAuthSock.md) | 1 | 6 | [list](index/_module-xsession.md#options-under-sshauthsock) |
| [systemd](systemd.md) | 1 | 39 | [list](index/_module-xsession.md#options-under-systemd) |
| [targets](targets.md) | 1 | 84 | [list](index/_module-xsession.md#options-under-targets) |
| [uninstall](uninstall.md) | 1 | 1 | [list](index/_module-xsession.md#options-under-uninstall) |
| [vdirsyncer](vdirsyncer.md) | 1 | 22 | [list](index/_module-xsession.md#options-under-vdirsyncer) |
| wayland | 3 | 188 | [list](index/_module-xsession.md#options-under-wayland) |
| [xdg](xdg.md) | 1 | 100 | [list](index/_module-xsession.md#options-under-xdg) |
| [xfconf](xfconf.md) | 1 | 1 | [list](index/_module-xsession.md#options-under-xfconf) |
| [xresources](xresources.md) | 1 | 3 | [list](index/_module-xsession.md#options-under-xresources) |
| [xsession](xsession.md) | 4 | 163 | [list](index/_module-xsession.md#options-under-xsession) |
