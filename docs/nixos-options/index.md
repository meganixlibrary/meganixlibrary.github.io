---
title: "NixOS options"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11"
license: "MIT"
---

# NixOS options

All 26,323 options of NixOS 26.11, from Nixpkgs commit `2b3e32f383b898dd2d63f0133062d3f176925674`, on 2,067 pages.

- One page for each group of options that belong together. Everything of a service or a program is on one page: the options of `services.openssh` are in `services/openssh.md`.
- An option is on the page of the longest start of its name that has a page. Parts of a name such as `<name>` and `*` are not in the path. A page that would be too long keeps its start, and its largest parts are in a folder with its name.
- Every option is a heading of the second level with its full name in backticks, so one search for that line finds it:

  ```sh
  grep -rn '^## `services.openssh.enable`$' docs/nixos-options
  ```
- Under the heading, always in this order: the description, **Type**, **Default**, **Example**, **Related packages**, **Declared in**.

| Options under | Pages | Options | List of the pages |
|---|---|---|---|
| [\_module](_module.md) | 1 | 1 | [list](index/_module-security.md#options-under-_module) |
| [appstream](appstream.md) | 1 | 1 | [list](index/_module-security.md#options-under-appstream) |
| [boot](boot.md) | 21 | 382 | [list](index/_module-security.md#options-under-boot) |
| [console](console.md) | 1 | 7 | [list](index/_module-security.md#options-under-console) |
| [containers](containers.md) | 1 | 47 | [list](index/_module-security.md#options-under-containers) |
| [documentation](documentation.md) | 1 | 32 | [list](index/_module-security.md#options-under-documentation) |
| [ec2](ec2.md) | 1 | 3 | [list](index/_module-security.md#options-under-ec2) |
| [environment](environment.md) | 1 | 53 | [list](index/_module-security.md#options-under-environment) |
| [fileSystems](fileSystems.md) | 1 | 21 | [list](index/_module-security.md#options-under-filesystems) |
| [fonts](fonts.md) | 1 | 28 | [list](index/_module-security.md#options-under-fonts) |
| [gtk](gtk.md) | 1 | 1 | [list](index/_module-security.md#options-under-gtk) |
| [hardware](hardware.md) | 79 | 380 | [list](index/_module-security.md#options-under-hardware) |
| [i18n](i18n.md) | 1 | 27 | [list](index/_module-security.md#options-under-i18n) |
| [image](image.md) | 1 | 28 | [list](index/_module-security.md#options-under-image) |
| [lib](lib.md) | 1 | 1 | [list](index/_module-security.md#options-under-lib) |
| [lix](lix.md) | 1 | 11 | [list](index/_module-security.md#options-under-lix) |
| [location](location.md) | 1 | 3 | [list](index/_module-security.md#options-under-location) |
| [meta](meta.md) | 1 | 2 | [list](index/_module-security.md#options-under-meta) |
| modular services | 8 | 50 | [list](index/_module-security.md#options-under-modular-services) |
| [networking](networking.md) | 37 | 399 | [list](index/_module-security.md#options-under-networking) |
| [nix](nix.md) | 1 | 68 | [list](index/_module-security.md#options-under-nix) |
| [nixops](nixops.md) | 1 | 1 | [list](index/_module-security.md#options-under-nixops) |
| [nixpkgs](nixpkgs.md) | 1 | 11 | [list](index/_module-security.md#options-under-nixpkgs) |
| [openstack](openstack.md) | 1 | 3 | [list](index/_module-security.md#options-under-openstack) |
| [power](power.md) | 1 | 36 | [list](index/_module-security.md#options-under-power) |
| [powerManagement](powerManagement.md) | 1 | 12 | [list](index/_module-security.md#options-under-powermanagement) |
| programs | 239 | 920 | [list](index/_module-security.md#options-under-programs) |
| [qt](qt.md) | 1 | 3 | [list](index/_module-security.md#options-under-qt) |
| [security](security.md) | 29 | 433 | [list](index/_module-security.md#options-under-security) |
| [services](services.md) | 1,561 | 22,137 | [\_ to o](index/services-_-o.md#options-under-services-_), [p to z](index/services-p-z.md#options-under-services-p) |
| [specialisation](specialisation.md) | 1 | 3 | [list](index/specialisation-zramSwap.md#options-under-specialisation) |
| [swapDevices](swapDevices.md) | 1 | 18 | [list](index/specialisation-zramSwap.md#options-under-swapdevices) |
| [system](system.md) | 1 | 68 | [list](index/specialisation-zramSwap.md#options-under-system) |
| [systemd](systemd.md) | 27 | 636 | [list](index/specialisation-zramSwap.md#options-under-systemd) |
| [time](time.md) | 1 | 2 | [list](index/specialisation-zramSwap.md#options-under-time) |
| [users](users.md) | 7 | 137 | [list](index/specialisation-zramSwap.md#options-under-users) |
| [virtualisation](virtualisation.md) | 30 | 324 | [list](index/specialisation-zramSwap.md#options-under-virtualisation) |
| [xdg](xdg.md) | 1 | 27 | [list](index/specialisation-zramSwap.md#options-under-xdg) |
| [zramSwap](zramSwap.md) | 1 | 7 | [list](index/specialisation-zramSwap.md#options-under-zramswap) |
