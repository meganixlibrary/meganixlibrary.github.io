---
title: "Writing DVDs"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Writing_DVDs"
license: "MIT"
updated: "2024-04-19"
revision: 12243
categories: ["Cookbook", "Applications"]
---

# Writing DVDs

There seems to be various issues (permissions) with DVD burning programs not working out of the box. This is what I do:

```shell
nix-shell -p k3b dvdplusrwtools
```

You may need to set a newer packages version with `-I nixpkgs=`

and then

```shell
env QT_PLUGIN_PATH=/nix/store/d7q3q6wmfccss8gcp09r33xg0wkbz9gb-qtbase-5.11.0-bin/lib/qt-5.11/plugins/ k3b
```

where `QT_PLUGIN_PATH` is an appropriate store path. See also [Qt#qt.qpa.plugin:\_Could_not_find_the_Qt_platform_plugin\_.22xcb.22_in\_.22.22](Qt.md)

> **Warning:** Changing the nix store can lead to inconsistencies which are hard to debug. It is better to use security.wrappers when using NixOS

As suggested  by <https://github.com/NixOS/nixpkgs/issues/19154#issuecomment-647005545> calling `sudo mount -o remount,rw /nix/store)` and changing the program permissions in K3b (Settings -> Configure k3b -> programs -> Permissions "tab") fixes the problem. (Tested with nixos 20.09 february 2021).
