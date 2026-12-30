---
title: "programs.google-chrome"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.google-chrome"
license: "MIT"
options: 5
---

# programs.google-chrome

## `programs.google-chrome.enable`

Whether to enable Google Chrome browser.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/google-chrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/google-chrome.nix)

## `programs.google-chrome.package`

The google-chrome package to use.

**Type:** `package`

**Default:**

```nix
pkgs.google-chrome
```

**Declared in:** [nixos/modules/programs/google-chrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/google-chrome.nix)

## `programs.google-chrome.commandLineArgs`

Extra command line arguments passed to Google Chrome.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--disable-gpu"
  "--enable-features=VaapiVideoDecoder"
]
```

**Declared in:** [nixos/modules/programs/google-chrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/google-chrome.nix)

## `programs.google-chrome.extensions`

List of Chrome extension IDs to force install.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "cjpalhdlnbpafiamejdnhcphjbkeiagm"
  "nngceckbapebfimnlniiiahkandclblb"
]
```

**Declared in:** [nixos/modules/programs/google-chrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/google-chrome.nix)

## `programs.google-chrome.policies`

Chrome enterprise policies written to managed policies JSON.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HomepageLocation = "https://nixos.org";
  PasswordManagerEnabled = false;
}
```

**Declared in:** [nixos/modules/programs/google-chrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/google-chrome.nix)
