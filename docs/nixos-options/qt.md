---
title: "qt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=qt"
license: "MIT"
options: 3
---

# qt

## `qt.enable`

Whether to enable Qt configuration, including theming.

Enabling this option is necessary for Qt plugins to work in the installed profiles (e.g.: `nix-env -i` or `environment.systemPackages`).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/config/qt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/qt.nix)

## `qt.platformTheme`

Selects the platform theme to use for Qt applications.

The options are

- `gnome`: Use GNOME theme with [qgnomeplatform](https://github.com/FedoraQt/QGnomePlatform)
- `kde`: Use Qt settings from Plasma.
- `lxqt`: Use LXQt style set using the [lxqt-config-appearance](https://github.com/lxqt/lxqt-config) application.
- `qt5ct`: Use Qt style set using the [qt5ct](https://sourceforge.net/projects/qt5ct/) and [qt6ct](https://github.com/trialuser02/qt6ct) applications.

**Type:** `null or one of "gnome", "kde", "lxqt", "qt5ct"`

**Default:**

```nix
null
```

**Example:**

```nix
"gnome"
```

**Related packages:**

- [`pkgs.qgnomeplatform`](https://search.nixos.org/packages?show=qgnomeplatform&sort=relevance&query=qgnomeplatform)
- [`pkgs.qgnomeplatform-qt6`](https://search.nixos.org/packages?show=qgnomeplatform-qt6&sort=relevance&query=qgnomeplatform-qt6)
- [`pkgs.libsForQt5.qt5ct`](https://search.nixos.org/packages?show=libsForQt5.qt5ct&sort=relevance&query=libsForQt5.qt5ct)
- [`pkgs.libsForQt5.qtstyleplugins`](https://search.nixos.org/packages?show=libsForQt5.qtstyleplugins&sort=relevance&query=libsForQt5.qtstyleplugins)
- [`pkgs.kdePackages.plasma-integration`](https://search.nixos.org/packages?show=kdePackages.plasma-integration&sort=relevance&query=kdePackages.plasma-integration)
- [`pkgs.kdePackages.systemsettings`](https://search.nixos.org/packages?show=kdePackages.systemsettings&sort=relevance&query=kdePackages.systemsettings)
- [`pkgs.lxqt.lxqt-config`](https://search.nixos.org/packages?show=lxqt.lxqt-config&sort=relevance&query=lxqt.lxqt-config)
- [`pkgs.lxqt.lxqt-qtplugin`](https://search.nixos.org/packages?show=lxqt.lxqt-qtplugin&sort=relevance&query=lxqt.lxqt-qtplugin)
- [`pkgs.qt6Packages.qt6ct`](https://search.nixos.org/packages?show=qt6Packages.qt6ct&sort=relevance&query=qt6Packages.qt6ct)

**Declared in:** [nixos/modules/config/qt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/qt.nix)

## `qt.style`

Selects the style to use for Qt applications.

The options are

- `adwaita`, `adwaita-dark`, `adwaita-highcontrast`, `adawaita-highcontrastinverse`: Use Adwaita Qt style with [adwaita](https://github.com/FedoraQt/adwaita-qt)
- `breeze`: Use the Breeze style from [breeze](https://github.com/KDE/breeze)
- `bb10bright`, `bb10dark`, `cleanlooks`, `motif`, `plastique`: Use styles from [qtstyleplugins](https://github.com/qt/qtstyleplugins)
- `kvantum`: Use styles from [kvantum](https://github.com/tsujan/Kvantum)

**Type:** `null or one of "adwaita", "adwaita-dark", "adwaita-highcontrast", "adwaita-highcontrastinverse", "bb10bright", "bb10dark", "breeze", "cde", "cleanlooks", "kvantum", "motif", "plastique"`

**Default:**

```nix
null
```

**Example:**

```nix
"adwaita"
```

**Related packages:**

- [`pkgs.adwaita-qt`](https://search.nixos.org/packages?show=adwaita-qt&sort=relevance&query=adwaita-qt)
- [`pkgs.adwaita-qt6`](https://search.nixos.org/packages?show=adwaita-qt6&sort=relevance&query=adwaita-qt6)
- [`pkgs.libsForQt5.qtstyleplugin-kvantum`](https://search.nixos.org/packages?show=libsForQt5.qtstyleplugin-kvantum&sort=relevance&query=libsForQt5.qtstyleplugin-kvantum)
- [`pkgs.libsForQt5.qtstyleplugins`](https://search.nixos.org/packages?show=libsForQt5.qtstyleplugins&sort=relevance&query=libsForQt5.qtstyleplugins)
- [`pkgs.qt6Packages.qtstyleplugin-kvantum`](https://search.nixos.org/packages?show=qt6Packages.qtstyleplugin-kvantum&sort=relevance&query=qt6Packages.qtstyleplugin-kvantum)

**Declared in:** [nixos/modules/config/qt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/qt.nix)
