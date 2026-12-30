---
title: "Mozc"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Mozc"
license: "MIT"
updated: "2025-06-10"
revision: 22850
---

# Mozc

Mozc is a Japanese input method editor (IME) originated from Google Japanese Input.

Currently nixpkgs contains 2 variants:

- **Mozc** which is vanilla ([`fcitx5-mozc`](https://search.nixos.org/packages?show=fcitx5-mozc) and [`ibus-engines.mozc`](https://search.nixos.org/packages?show=ibus-engines.mozc))
- **Mozc UT** which has enhanced dictionaries ([`fcitx5-mozc-ut`](https://search.nixos.org/packages?show=fcitx5-mozc-ut) and [`ibus-engines.mozc-ut`](https://search.nixos.org/packages?show=ibus-engines.mozc-ut))

## Installation

### Fcitx5

See [Fcitx5](Fcitx5.md) for further information.

```nix
i18n.inputMethod = {
  enable = true;
  type = "fcitx5";
  fcitx5.addons = with pkgs; [
    # fcitx5-mozc
    fcitx5-mozc-ut
    fcitx5-gtk
  ];
};
```

### IBus

See [IBus](IBus.md) for further information.

```nix
i18n.inputMethod = {
  enable = true;
  type = "ibus";
  ibus.engines = with pkgs.ibus-engines; [
    # mozc
    mozc-ut
  ];
};
```

> **Note:** Currently all dictionaries with [`mozcdic-ut-`](https://search.nixos.org/packages?show=mozcdic-ut-) prefix are automatically installed if [`mozc-ut`](https://search.nixos.org/packages?show=mozc-ut) is installed. (See [pkgs/by-name/mo/mozc-ut/package.nix](https://github.com/NixOS/nixpkgs/blob/nixos-25.05/pkgs/by-name/mo/mozc-ut/package.nix).) End users usually do not need to think about these packages (unless they would like to exclude some of them).
