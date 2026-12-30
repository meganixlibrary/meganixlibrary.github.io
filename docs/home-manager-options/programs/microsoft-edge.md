---
title: "programs.microsoft-edge"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/microsoft-edge.html"
license: "MIT"
options: 1
---

# programs.microsoft-edge

## `programs.microsoft-edge.nativeMessagingHosts`

List of Microsoft Edge native messaging hosts to install.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.keepassxc
]
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)
