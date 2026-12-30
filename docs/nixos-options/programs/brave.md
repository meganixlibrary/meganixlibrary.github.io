---
title: "programs.brave"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.brave"
license: "MIT"
options: 4
---

# programs.brave

## `programs.brave.enable`

Whether to enable the Brave web browser.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/brave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/brave.nix)

## `programs.brave.package`

The brave package to use.

**Type:** `package`

**Default:**

```nix
pkgs.brave
```

**Declared in:** [nixos/modules/programs/brave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/brave.nix)

## `programs.brave.extensions`

List of Brave (Chromium-style) extensions to force-install. These work the same way as Chromium extensions: a Chrome Web Store ID, optionally followed by `;url-to-update-manifest.xml`.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/brave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/brave.nix)

## `programs.brave.policies`

Additional Brave Enterprise policy settings. These follow the same format as Chromium policies: <https://support.brave.app/hc/en-us/articles/360039248271-Group-Policy>

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BraveRewardsDisabled = false;
  MetricsReportingEnabled = false;
  SyncDisabled = true;
}
```

**Declared in:** [nixos/modules/programs/brave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/brave.nix)
