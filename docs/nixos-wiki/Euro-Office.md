---
title: "Euro-Office"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Euro-Office"
license: "MIT"
updated: "2026-12-08"
revision: 35721
categories: ["Web Applications", "Applications"]
---

# Euro-Office

[Euro-Office](https://github.com/Euro-Office/) can be used as a standalone desktop editor or integrated web application to collaboratively edit documents, presentations, spreadsheets and even PDF files.

## Desktop editor

> **Warning:** The Euro-Office-Desktopeditors package is not yet upstream and will be available in the upcoming NixOS 26.11 release.

To install the desktop editor, add following line to your system configuration.

```nix
environment.systemPackages = [ pkgs.euro-office-desktopeditors ];
```

After this, simply run `euro-office-desktopeditors`.

## Document server

> **Warning:** The Euro-Office-Documentserver package is not yet upstream and will be available in the upcoming NixOS 26.11 release.

Following snippet runs a Euro-Office-Documentserver instance on localhost. For integration into [Nextcloud](Nextcloud.md), see the [corresponding section](Nextcloud.md#onlyoffice).

```
services.onlyoffice = {
  enable = true;
  package = pkgs.euro-office-documentserver;
  hostname = "localhost";
  securityNonceFile = "${pkgs.writeText "nixos-test-euro-office-nonce.conf" ''
    set $secure_link_secret "nixostest";
  ''}";
};
```

Note the example above leaks the secret into your nix store - you should review a [secrets management approach](Comparison_of_secret_managing_schemes.md) and make sure you pick a unique secret.

## Troubleshooting

### Crash when saving documents

On systems using standalone window managers, Euro-Office may crash when using Save or Save As with the following error:

```text
 Could not load a pixbuf from /org/gtk/libgtk/icons/16x16/status/document-open-symbolic.symbolic.png.
This may indicate that pixbuf loaders or the mime database could not be found.
**
Gtk:ERROR:../gtk/gtkiconhelper.c:495:ensure_surface_for_gicon: assertion failed (error == NULL): Failed to load /org/gtk/libgtk/icons/16x16/status/image-missing.png: Couldn’t allocate memory for loading PNG (gdk-pixbuf-error-quark, 1)
Bail out! Gtk:ERROR:../gtk/gtkiconhelper.c:495:ensure_surface_for_gicon: assertion failed (error == NULL): Failed to load /org/gtk/libgtk/icons/16x16/status/image-missing.png: Couldn’t allocate memory for loading PNG (gdk-pixbuf-error-quark, 1)
```

As a workaround, enable the XDG Portal by adding the following to your system configuration:

```nix
xdg.portal = {
  enable = true;
  extraPortals = [ pkgs.xdg-desktop-portal-gtk ];
  config.common.default = "gtk";
};
```

This workaround has been tested successfully with Euro-Office 9.3.5-2 using Awesome WM under X11.

## See also

- [ONLYOFFICE](ONLYOFFICE.md) and [ONLYOFFICE DocumentServer](ONLYOFFICE_DocumentServer.md), the original suite which Euro-Office was forked of. Compared to Euro-Office, the licensing is more strict and the development of the applications less community-driven.
- [Collabora Online](Nextcloud.md#collabora-online), part of the Nextcloud web-based office suite, based on a LibreOffice engine.
- [LibreOffice](LibreOffice.md), a multi-platform office suite. It consists of programs for word processing (Writer); creating and editing spreadsheets (Calc), slideshows (Impress), diagrams and drawings (Draw); working with databases (Base); and composing mathematical formulae (Math).
