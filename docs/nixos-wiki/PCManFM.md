---
title: "PCManFM"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/PCManFM"
license: "MIT"
updated: "2024-10-28"
revision: 18184
categories: ["Applications", "File Manager"]
---

# PCManFM

[PCManFM](https://en.wikipedia.org/wiki/PCMan_File_Manager) is a free file manager application and the standard file manager of LXDE.

## Installation

Install the `pcmanfm` package.

### Additional features

Add `lxmenu-data` to be offered a list of "Installed applications" when opening a file.

Add `shared-mime-info` to recognise different file types.

#### USB Automounting

For USB mounting support, add the following line to your configuration:

```nix
    services.gvfs.enable = true;
```

If automounting still does not work you may need to explicitly enable `devmon` and `udisks2`. Keep in mind that all removable media will automatically mounted even without pcmanfm running.

`configuration.nix`

```nix
    services.udisks2.enable = true;
    services.devmon.enable = true;
```

#### SAMBA mount support

Configuration can be found under the [Samba wiki page](Samba.md).
