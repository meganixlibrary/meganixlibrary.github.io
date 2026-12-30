---
title: "programs.am2rlauncher"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/am2rlauncher.html"
license: "MIT"
options: 3
---

# programs.am2rlauncher

## `programs.am2rlauncher.enable`

Whether to enable am2rlauncher.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/am2rlauncher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/am2rlauncher.nix)

## `programs.am2rlauncher.package`

The am2rlauncher package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.am2rlauncher
```

**Declared in:** [home-manager/modules/programs/am2rlauncher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/am2rlauncher.nix)

## `programs.am2rlauncher.config`

Config file for am2rlauncher in XML format. You can see the available options by modifying the settings in the GUI and looking at \$XDG_CONFIG_HOME/AM2RLauncher/config.xml.

**Type:** `string or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
''
  <?xml version="1.0" encoding="utf-8"?>
  <settings xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" AutoUpdateAM2R="false" AutoUpdateLauncher="true" Language="English" MusicHQPC="false" MusicHQAndroid="false" MirrorIndex="0" ProfileIndex="null" CustomMirrorEnabled="false" CustomMirrorText="" ProfileDebugLog="true" Width="600" Height="600" IsMaximized="false" />
''
```

**Declared in:** [home-manager/modules/programs/am2rlauncher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/am2rlauncher.nix)
