---
title: "programs.chromium"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/chromium.html"
license: "MIT"
options: 11
---

# programs.chromium

## `programs.chromium.enable`

Whether to enable Chromium.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.package`

The Chromium package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.chromium
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.commandLineArgs`

List of command-line arguments to be passed to Chromium.

For a list of common switches, see [Chrome switches](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/chrome/common/chrome_switches.h).

To search switches for other components, see [Chromium codesearch](https://source.chromium.org/search?q=file:switches.cc&ss=chromium%2Fchromium%2Fsrc).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--enable-logging=stderr"
  "--ignore-gpu-blocklist"
]
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.dictionaries`

List of Chromium dictionaries to install.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.hunspellDictsChromium.en_US
]
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.extensions`

List of Chromium extensions to install. To find the extension ID, check its URL on the [Chrome Web Store](https://chrome.google.com/webstore/category/extensions).

To install extensions outside of the Chrome Web Store set `updateUrl` or `crxPath` and `version` as explained in the [Chrome documentation](https://developer.chrome.com/docs/extensions/mv2/external_extensions).

When using `pkgs.ungoogled-chromium` on Linux, prefer `crxPath` and `version`. The default Chrome Web Store update URL is generally not sufficient there.

Proprietary Google Chrome on macOS only supports extensions from the Chrome Web Store.

**Type:** `list of ((submodule) or string convertible to it)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  { id = "cjpalhdlnbpafiamejdnhcphjbkeiagm"; } # ublock origin
  {
    id = "dcpihecpambacapedldabdbpakmachpb";
    updateUrl = "https://raw.githubusercontent.com/iamadamdev/bypass-paywalls-chrome/master/updates.xml";
  }
  {
    id = "aaaaaaaaaabbbbbbbbbbcccccccccc";
    crxPath = "/home/share/extension.crx";
    version = "1.0";
  }
]
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.extensions.*.crxPath`

Path to the extension's crx file.

Proprietary Google Chrome on macOS does not support local crx installation.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.extensions.*.id`

The extension's ID from the Chrome Web Store url or the unpacked crx.

**Type:** `string matching the pattern [a-zA-Z]{32}`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.extensions.*.updateUrl`

URL of the extension's update manifest XML file.

Proprietary Google Chrome on macOS only supports the Chrome Web Store update URL.

**Type:** `string`

**Default:**

```nix
"https://clients2.google.com/service/update2/crx"
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.extensions.*.version`

The extension's version, required for local installation.

Proprietary Google Chrome on macOS does not support local crx installation.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.finalPackage`

Resulting customized Chromium package.

This includes any Home Manager customizations such as `commandLineArgs` or `plasmaSupport`, and can be referenced from other Home Manager options through `config.programs.chromium.finalPackage`.

**Type:** `null or package` (read only)

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/chromium.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chromium.nix)

## `programs.chromium.nativeMessagingHosts`

List of Chromium native messaging hosts to install.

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
