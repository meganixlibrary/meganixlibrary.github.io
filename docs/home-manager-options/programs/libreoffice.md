---
title: "programs.libreoffice"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/libreoffice.html"
license: "MIT"
options: 3
---

# programs.libreoffice

## `programs.libreoffice.enable`

Whether to enable LibreOffice, a comprehensive office suite..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/libreoffice.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/libreoffice.nix)

## `programs.libreoffice.package`

The libreoffice package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.libreoffice
```

**Example:**

```nix
pkgs.libreoffice-qt
```

**Declared in:** [home-manager/modules/programs/libreoffice.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/libreoffice.nix)

## `programs.libreoffice.settings`

Configuration written to `$XDG_CONFIG_HOME/libreoffice/4/user/registrymodifications.xcu`.

Available options are documented as tooltips in the `Expert Configuration` dialog.

Warning: this will silently delete the existing configuration file, regardless of whether it is a file or a link; please back up your configuration entries before migrating.

**Type:** `attribute set of attribute set of (boolean or floating point number or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/org.openoffice.Office.Common/Filter/PDF/Export" = {
    PDFUACompliance = true;
    SelectPdfVersion = 4;
  };
}
```

**Declared in:** [home-manager/modules/programs/libreoffice.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/libreoffice.nix)
