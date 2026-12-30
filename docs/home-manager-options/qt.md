---
title: "qt"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/qt.html"
license: "MIT"
options: 15
---

# qt

## `qt.enable`

Whether to enable Qt 5 and 6 configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/qt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt)

## `qt.kde.settings`

A set of values to be modified by `kwriteconfig6`.

The example value would cause the following command to run in the activation script:

```shell
kwriteconfig6 --file $XDG_CONFIG_HOME/powermanagementprofilesrc \
              --group AC \
              --group HandleButtonEvents \
              --group lidAction \
              --key lidAction \
              32
```

Note, `null` values will delete the corresponding entry instead of inserting any value.

**Type:** `attribute set of (KDE option value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  powermanagementprofilesrc = {
    AC = {
      HandleButtonEvents = {
        lidAction = 32;
      };
    };
  };
}
```

**Declared in:** [home-manager/modules/misc/qt/kconfig.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt/kconfig.nix)

## `qt.kvantum.enable`

Whether to enable Kvantum configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/qt/kvantum.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt/kvantum.nix)

## `qt.kvantum.settings`

Global configuration settings written to `$XDG_CONFIG_HOME/Kvantum/kvantum.kvconfig`.

**Type:** `open submodule of attribute set of section of a kvconfig file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Applications = {
    KvArc = [
      "app1"
      "app2"
    ];
    KvFlat = [
      "app3"
    ];
  };
  General = {
    theme = "KvAdapta";
  };
  SomethingElse = {
    foo = "bar";
  };
}
```

**Declared in:** [home-manager/modules/misc/qt/kvantum.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt/kvantum.nix)

## `qt.kvantum.settings.Applications`

Application configuration settings for Kvantum.

Themes set here will override [`qt.kvantum.settings.General.theme`](#qtkvantumsettingsgeneraltheme) for their specific applications.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  KvArc = [
    "app1"
    "app2"
  ];
  KvFlat = [
    "app3"
  ];
}
```

**Declared in:** [home-manager/modules/misc/qt/kvantum.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt/kvantum.nix)

## `qt.kvantum.settings.General`

General configuration settings for Kvantum.

**Type:** `open submodule of section of a kvconfig file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  theme = "KvAdapta";
}
```

**Declared in:** [home-manager/modules/misc/qt/kvantum.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt/kvantum.nix)

## `qt.kvantum.settings.General.theme`

The default Kvantum theme to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"KvAdapta"
```

**Declared in:** [home-manager/modules/misc/qt/kvantum.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt/kvantum.nix)

## `qt.kvantum.themes`

Theme packages to install to `$XDG_CONFIG_HOME/Kvantum/`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  gruvbox-kvantum
  catppuccin-kvantum
]
```

**Declared in:** [home-manager/modules/misc/qt/kvantum.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt/kvantum.nix)

## `qt.platformTheme`

Platform theme configuration for Qt applications.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/misc/qt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt)

## `qt.platformTheme.package`

Theme package to be used in Qt5/Qt6 applications. Auto-detected from [`qt.platformTheme.name`](#qtplatformthemename) if possible. See its documentation for available options.

**Type:** `null or package or list of package`

**Default:**

```nix
null
```

**Example:**

```nix
[pkgs.adwaita-qt pkgs.adwaita-qt6]
```

**Declared in:** [home-manager/modules/misc/qt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt)

## `qt.platformTheme.name`

Platform theme to use for Qt applications.

Some examples are

- `gtk`

  Use Qt's [GTK platform theme plugin](https://github.com/qt/qtbase/tree/dev/src/plugins/platformthemes/gtk3)

- `gtk2`

  Use GTK2 theme with [`qtstyleplugins`](https://github.com/qt/qtstyleplugins) and [`qt6gtk2`](https://github.com/trialuser02/qt6gtk2)

- `gtk3`

  Use [GTK3 integration](https://github.com/qt/qtbase/tree/dev/src/plugins/platformthemes/gtk3) for file picker dialogs, font and theme configuration

- `adwaita`

  Use Adwaita theme with [`qadwaitadecorations`](https://github.com/FedoraQt/QAdwaitaDecorations)

- `lxqt`

  Use LXQt theme style set using the [`lxqt-config-appearance`](https://github.com/lxqt/lxqt-config) application

- `qtct`

  Use Qt style set using [`qt5ct`](https://github.com/desktop-app/qt5ct) and [`qt6ct`](https://github.com/trialuser02/qt6ct) applications

- `kde`

  Use Qt settings from Plasma

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"adwaita"
```

**Related packages:**

- [`pkgs.qadwaitadecorations`](https://search.nixos.org/packages?show=qadwaitadecorations&sort=relevance&query=qadwaitadecorations)
- [`pkgs.qadwaitadecorations-qt6`](https://search.nixos.org/packages?show=qadwaitadecorations-qt6&sort=relevance&query=qadwaitadecorations-qt6)
- [`pkgs.libsForQt5.plasma-integration`](https://search.nixos.org/packages?show=libsForQt5.plasma-integration&sort=relevance&query=libsForQt5.plasma-integration)
- [`pkgs.libsForQt5.qt5ct`](https://search.nixos.org/packages?show=libsForQt5.qt5ct&sort=relevance&query=libsForQt5.qt5ct)
- [`pkgs.libsForQt5.qtstyleplugins`](https://search.nixos.org/packages?show=libsForQt5.qtstyleplugins&sort=relevance&query=libsForQt5.qtstyleplugins)
- [`pkgs.libsForQt5.systemsettings`](https://search.nixos.org/packages?show=libsForQt5.systemsettings&sort=relevance&query=libsForQt5.systemsettings)
- [`pkgs.kdePackages.plasma-integration`](https://search.nixos.org/packages?show=kdePackages.plasma-integration&sort=relevance&query=kdePackages.plasma-integration)
- [`pkgs.kdePackages.systemsettings`](https://search.nixos.org/packages?show=kdePackages.systemsettings&sort=relevance&query=kdePackages.systemsettings)
- [`pkgs.lxqt.lxqt-config`](https://search.nixos.org/packages?show=lxqt.lxqt-config&sort=relevance&query=lxqt.lxqt-config)
- [`pkgs.lxqt.lxqt-qtplugin`](https://search.nixos.org/packages?show=lxqt.lxqt-qtplugin&sort=relevance&query=lxqt.lxqt-qtplugin)
- [`pkgs.qt6Packages.qt6ct`](https://search.nixos.org/packages?show=qt6Packages.qt6ct&sort=relevance&query=qt6Packages.qt6ct)
- [`pkgs.qt6Packages.qt6gtk2`](https://search.nixos.org/packages?show=qt6Packages.qt6gtk2&sort=relevance&query=qt6Packages.qt6gtk2)

**Declared in:** [home-manager/modules/misc/qt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt)

## `qt.qt5ctSettings`

Qtct configuration. Writes settings to `qt5ct/qt5ct.conf` file. Lists will be translated to comma-separated strings. Fonts must be quoted (see example).

**Type:** `null or (attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  Appearance = {
    icon_theme = "Papirus-Dark";
    standard_dialogs = "xdgdesktopportal";
    style = "kvantum";
  };
  Fonts = {
    fixed = "\"DejaVuSansM Nerd Font Mono,12\"";
    general = "\"DejaVu Sans,12\"";
  };
}
```

**Declared in:** [home-manager/modules/misc/qt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt)

## `qt.qt6ctSettings`

Qtct configuration. Writes settings to `qt6ct/qt6ct.conf` file. Lists will be translated to comma-separated strings. Fonts must be quoted (see example).

**Type:** `null or (attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  Appearance = {
    icon_theme = "Papirus-Dark";
    standard_dialogs = "xdgdesktopportal";
    style = "kvantum";
  };
  Fonts = {
    fixed = "\"DejaVuSansM Nerd Font Mono,12\"";
    general = "\"DejaVu Sans,12\"";
  };
}
```

**Declared in:** [home-manager/modules/misc/qt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt)

## `qt.style.package`

Theme package to be used in Qt5/Qt6 applications. Auto-detected from [`qt.style.name`](#qtstylename) if possible. See its documentation for available options.

**Type:** `null or package or list of package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.adwaita-qt
```

**Declared in:** [home-manager/modules/misc/qt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt)

## `qt.style.name`

Style to use for Qt5/Qt6 applications. Case-insensitive.

Some examples are

- `adwaita`, `adwaita-dark`, `adwaita-highcontrast`, `adwaita-highcontrastinverse`

  Use the Adwaita style from [`adwaita-qt`](https://github.com/FedoraQt/adwaita-qt)

- `breeze`

  Use the Breeze style from [`breeze`](https://github.com/KDE/breeze)

- `bb10bright`, `bb10dark`, `cde`, `cleanlooks`, `gtk2`, `motif`, `plastique`

  Use styles from [`qtstyleplugins`](https://github.com/qt/qtstyleplugins)

- `kvantum`

  Use styles from [`kvantum`](https://github.com/tsujan/Kvantum)

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"adwaita-dark"
```

**Related packages:**

- [`pkgs.adwaita-qt`](https://search.nixos.org/packages?show=adwaita-qt&sort=relevance&query=adwaita-qt)
- [`pkgs.adwaita-qt6`](https://search.nixos.org/packages?show=adwaita-qt6&sort=relevance&query=adwaita-qt6)
- [`pkgs.libsForQt5.breeze-qt5`](https://search.nixos.org/packages?show=libsForQt5.breeze-qt5&sort=relevance&query=libsForQt5.breeze-qt5)
- [`pkgs.libsForQt5.qtstyleplugin-kvantum`](https://search.nixos.org/packages?show=libsForQt5.qtstyleplugin-kvantum&sort=relevance&query=libsForQt5.qtstyleplugin-kvantum)
- [`pkgs.libsForQt5.qtstyleplugins`](https://search.nixos.org/packages?show=libsForQt5.qtstyleplugins&sort=relevance&query=libsForQt5.qtstyleplugins)
- [`pkgs.qt6Packages.qt6gtk2`](https://search.nixos.org/packages?show=qt6Packages.qt6gtk2&sort=relevance&query=qt6Packages.qt6gtk2)
- [`pkgs.qt6Packages.qtstyleplugin-kvantum`](https://search.nixos.org/packages?show=qt6Packages.qtstyleplugin-kvantum&sort=relevance&query=qt6Packages.qtstyleplugin-kvantum)

**Declared in:** [home-manager/modules/misc/qt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/qt)
