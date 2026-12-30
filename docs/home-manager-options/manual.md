---
title: "manual"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/manual.html"
license: "MIT"
options: 3
---

# manual

## `manual.html.enable`

Whether to install the HTML manual. This also installs the `home-manager-help` tool, which opens a local copy of the Home Manager manual in the system web browser.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/manual.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/manual.nix)

## `manual.json.enable`

Whether to install a JSON formatted list of all Home Manager options. This can be located at `<profile directory>/share/doc/home-manager/options.json`, and may be used for navigating definitions, auto-completing, and other miscellaneous tasks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/manual.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/manual.nix)

## `manual.manpages.enable`

Whether to install the configuration manual page. The manual can be reached by `man home-configuration.nix`.

When looking at the manual page pretend that all references to NixOS stuff are actually references to Home Manager stuff. Thanks!

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/manual.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/manual.nix)
