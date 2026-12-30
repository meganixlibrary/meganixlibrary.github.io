---
title: "Nemo"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Nemo"
license: "MIT"
updated: "2026-05-25"
revision: 32058
categories: ["Applications", "File Manager"]
---

# Nemo

[Nemo](https://github.com/linuxmint/nemo) is the default file manager for [Cinnamon](Cinnamon.md). It is a fork of [GNOME's Nautilus](Nautilus.md).

## Installation

Install the [`nemo-with-extensions`](https://search.nixos.org/packages?show=nemo-with-extensions) or [`nemo`](https://search.nixos.org/packages?show=nemo) package.

> **Note:** Nemo uses the gvfs service for the Devices & Network tabs. If they aren't showing up in NixOS, make sure to set [`services.gvfs.enable`](https://search.nixos.org/packages?show=services.gvfs.enable) to true

## Configuration

### Set Nemo as default file browser

#### Home-Manager

To set Nemo as the default file browser, [create a desktop entry](Default_applications.md) and set it as a default application using [Home Manager](Home_Manager.md):

`~/.config/home-manager/home.nix`
```nix
xdg.desktopEntries.nemo = {
    name = "Nemo";
    exec = "${pkgs.nemo-with-extensions}/bin/nemo";
};
xdg.mimeApps = {
    enable = true;
    defaultApplications = {
        "inode/directory" = [ "nemo.desktop" ];
        "application/x-gnome-saved-search" = [ "nemo.desktop" ];
    };
};
```

#### NixOS

On NixOS, you don't need to create a nemo.desktop file. Just add the following to your configuration:

```nixos
# configuration.nix

{ config, pkgs, ... }:
{
  # ...
  xdg = {
    mime.defaultApplications = {
      "inode/directory" = [ "nemo.desktop" ];
      "application/x-gnome-saved-search" = [ "nemo.desktop" ];
    };
  };
  # ...
}
```

### Change the default terminal emulator for Nemo

To change the default terminal emulator for Nemo, set dconf.settings in the Home Manager config:

`~/.config/home-manager/home.nix`
```nix
dconf = {
    settings = {
        "org/cinnamon/desktop/applications/terminal" = {
            exec = "terminal-name";
            # exec-arg = ""; # argument
        };
    };
};
```

### Set keyboard shortcut for "Open in terminal"

To edit keyboard shortcuts, set dconf.settings and edit `~/.gnome2/accels/nemo` using Home Manager (replacing "F4" with the desired key combination):

`~/.config/home-manager/home.nix`
```nix
dconf = {
    settings = {
        "org/cinnamon/desktop/interface" = {
            can-change-accels = true;
        };
    };
};
home.file = {
    ".gnome2/accels/nemo".text = ''
    (gtk_accel_path "<Actions>/DirViewActions/OpenInTerminal" "F4")
    '';
};
```

`<Alt>`, `<Primary>`, and `<Shift>` can be used as key modifiers (for example, `<Primary><Shift>t`).

### With extensions

When using [`nemo-with-extensions`](https://search.nixos.org/packages?show=nemo-with-extensions), the default Mint installation plugins (aside from nemo-share) are provided by default: [`nemo-emblem`](https://search.nixos.org/packages?show=nemo-emblem), [`folder-color-switcher`](https://search.nixos.org/packages?show=folder-color-switcher), [`nemo-python`](https://search.nixos.org/packages?show=nemo-python), and [`nemo-fileroller`](https://search.nixos.org/packages?show=nemo-fileroller) are provided.

```nixos
# configuration.nix

{ config, pkgs, ... }:
{
  environment.systemPackages = (with pkgs; [
    (nemo-with-extensions.override {
      extensions = with pkgs; [ nemo-seahorse ];
      # useDefaultExtensions = false;  # Uncomment to not add default extensions
    })
  ]);
}
```

### Declarative preference configuration

Nemo preferences can be configured decoratively.

```nixos
{
  programs.dconf.profiles.user.databases = [
    {
      settings = {
        "org/nemo/preferences" = {
          click-policy = "double";
          date-format = "iso";
          show-advanced-permissions = true;
          show-hidden-files = true;
          show-toggle-extra-pane-toolbar = true;
          size-prefixes = "base-10";
          tooltips-in-icon-view = false;
          tooltips-in-list-view = false;
        };
        "org/nemo/preferences/menu-config" = {
          selection-menu-open-as-root = false;
          selection-menu-open-in-new-tab = false;
          selection-menu-pin = false;
        };
      };
    }
  ];
}
```

You can use [`dconf-editor`](https://search.nixos.org/packages?show=dconf-editor) to view existing dconf entries made through the Nemo preferences menu, or use [dconf-to-nixos](https://github.com/Denperidge/scripts/blob/main/development/dconf-to-nixos) to export your current preferences into copy-pasteable NixOS settings.

See [Nemo - ArchWiki](https://wiki.archlinux.org/index.php?title=Nemo) for further information.
