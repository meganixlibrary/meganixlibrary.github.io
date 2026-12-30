---
title: "programs.google-chrome"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/google-chrome.html"
license: "MIT"
options: 1
---

# programs.google-chrome

## `programs.google-chrome.nativeMessagingHosts`

List of Google Chrome native messaging hosts to install.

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
