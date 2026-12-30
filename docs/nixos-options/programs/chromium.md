---
title: "programs.chromium"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.chromium"
license: "MIT"
options: 11
---

# programs.chromium

## `programs.chromium.enable`

Whether to enable policies for chromium based browsers like Chromium, Google Chrome or Brave.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.enablePlasmaBrowserIntegration`

Whether to enable Native Messaging Host for Plasma Browser Integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.defaultSearchProviderEnabled`

Enable the default search provider.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.defaultSearchProviderSearchURL`

Chromium default search provider url.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://encrypted.google.com/search?q={searchTerms}&{google:RLZ}{google:originalQueryForSuggestion}{google:assistedQueryStats}{google:searchFieldtrialParameter}{google:searchClient}{google:sourceId}{google:instantExtendedEnabledParameter}ie={inputEncoding}"
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.defaultSearchProviderSuggestURL`

Chromium default search provider url for suggestions.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://encrypted.google.com/complete/search?output=chrome&q={searchTerms}"
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.extensions`

List of chromium extensions to install. For list of plugins ids see id in url of extensions on [chrome web store](https://chrome.google.com/webstore/category/extensions) page. To install a chromium extension not included in the chrome web store, append to the extension id a semicolon ";" followed by a URL pointing to an Update Manifest XML file. See [ExtensionInstallForcelist](https://cloud.google.com/docs/chrome-enterprise/policies/?policy=ExtensionInstallForcelist) for additional details.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "chlffgpmiacpedhhbkiomidkjlcfhogd" # pushbullet
  "mbniclmhobmnbdlbpiphghaielnnpgdp" # lightshot
  "gcbommkclmclpchllfjekcdonpmejbdp" # https everywhere
  "cjpalhdlnbpafiamejdnhcphjbkeiagm" # ublock origin
]
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.extraOpts`

Extra chromium policy options. These settings are locked and the user cannot change them in the browser later. A list of available policies can be found in the Chrome Enterprise documentation: <https://cloud.google.com/docs/chrome-enterprise/policies/> Make sure the selected policy is supported on Linux and your browser version.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "BrowserSignin" = 0;
  "SyncDisabled" = true;
  "PasswordManagerEnabled" = false;
  "SpellcheckEnabled" = true;
  "SpellcheckLanguage" = [
    "de"
    "en-US"
  ];
}
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.extraOptsRecommended`

Extra chromium policy options in recommended. These are default settings. The user can change them in the browser later if they want to. A list of available policies can be found in the Chrome Enterprise documentation: <https://cloud.google.com/docs/chrome-enterprise/policies/> Make sure the selected policy is supported on Linux and your browser version.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "BrowserSignin" = 0;
  "SyncDisabled" = true;
  "PasswordManagerEnabled" = false;
  "SpellcheckEnabled" = true;
  "SpellcheckLanguage" = [
    "de"
    "en-US"
  ];
}
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.homepageLocation`

Chromium default homepage

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://nixos.org"
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.initialPrefs`

Initial preferences are used to configure the browser for the first run. Unlike [`programs.chromium.extraOpts`](#programschromiumextraopts), initialPrefs can be changed by users in the browser settings. More information can be found in the Chromium documentation: <https://www.chromium.org/administrators/configuring-other-preferences/>

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "first_run_tabs" = [
    "https://nixos.org/"
  ];
}
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)

## `programs.chromium.plasmaBrowserIntegrationPackage`

The plasma-browser-integration package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kdePackages.plasma-browser-integration
```

**Declared in:** [nixos/modules/programs/chromium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/chromium.nix)
