---
title: "IBus"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/IBus"
license: "MIT"
updated: "2025-07-10"
revision: 23581
categories: ["Configuration", "NixOS Manual"]
---

# IBus

[IBus](https://en.wikipedia.org/wiki/Intelligent_Input_Bus) is a bus for various input methods.

## Installation

Enabling IBus is described in the [manual](https://nixos.org/nixos/manual/index.html#module-services-input-methods-ibus). To enable it is as follows:

`/etc/nixos/configuration.nix`
```nix
{ pkgs, lib, ... }:
{
  i18n.inputMethod = {
    enable = true;
    type = "ibus";
    ibus.engines = with pkgs.ibus-engines; [
      # Your engines here
    ];
  };
}
```

Available engines are listed under the `pkgs.ibus-engines` attribute set. The list of available engines can be viewed in the documentation for the [`i18n.inputMethod.ibus.engines`](https://search.nixos.org/options?show=i18n.inputMethod.ibus.engines)option.

After rebuilding and switching to the new configuration, you still need to logout from your session and login again for ibus to work correctly.

## Troubleshooting

### Custom emojis

Custom emojis can be added to the emoji selection dialog of IBus. This can be used to workaround the fact that GTK does not support compose rules which output more than one unicode codepoint. Here an example [Home Manager](Home_Manager.md) snippet.

`~/.config/home-manager/home.nix`
```nix
{ pkgs, lib, config, ... }:
let
  /* define here the list of desired favorite emoji */
  fav = {
    shrug = ''¯\_(ツ)_/¯'';
    "markdown-shrug" = ''¯\\\_(ツ)\_/¯'';
    flip = ''(╯°□°）╯︵ ┻━┻'';
  };
in
{
  dconf.settings."desktop/ibus/panel/emoji" = with lib.hm.gvariant; {
    favorite-annotations = mkArray type.string (lib.attrNames fav);
    favorites = mkArray type.string (lib.attrValues fav);
  };
}
```

Then, pressing `Ctrl+Shift+e` and then typing `shrug`, then hitting `Space` and `Return` will insert `¯\_(ツ)_/¯`.

## See also

- [Locales](Locales.md)
