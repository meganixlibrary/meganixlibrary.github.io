---
title: "programs.thunderbird"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.thunderbird"
license: "MIT"
options: 6
---

# programs.thunderbird

## `programs.thunderbird.enable`

Whether to enable Thunderbird mail client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/thunderbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunderbird.nix)

## `programs.thunderbird.package`

The thunderbird package to use.

**Type:** `package`

**Default:**

```nix
pkgs.thunderbird
```

**Declared in:** [nixos/modules/programs/thunderbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunderbird.nix)

## `programs.thunderbird.languagePacks`

The language packs to install.

**Type:** `list of (one of "af", "ar", "ast", "be", "bg", "br", "ca", "cak", "cs", "cy", "da", "de", "dsb", "el", "en-CA", "en-GB", "en-US", "es-AR", "es-ES", "es-MX", "et", "eu", "fi", "fr", "fy-NL", "ga-IE", "gd", "gl", "he", "hr", "hsb", "hu", "hy-AM", "id", "is", "it", "ja", "ka", "kab", "kk", "ko", "lt", "lv", "ms", "nb-NO", "nl", "nn-NO", "pa-IN", "pl", "pt-BR", "pt-PT", "rm", "ro", "ru", "sk", "sl", "sq", "sr", "sv-SE", "th", "tr", "uk", "uz", "vi", "zh-CN", "zh-TW")`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/thunderbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunderbird.nix)

## `programs.thunderbird.policies`

Group policies to install.

See [Thunderbird's documentation](https://github.com/thunderbird/policy-templates) for a list of available options.

This can be used to install extensions declaratively! Check out the documentation of the `ExtensionSettings` policy for details.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/thunderbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunderbird.nix)

## `programs.thunderbird.preferences`

Preferences to set from `about:config`.

Some of these might be able to be configured more ergonomically using policies.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/thunderbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunderbird.nix)

## `programs.thunderbird.preferencesStatus`

The status of `thunderbird.preferences`.

`status` can assume the following values:

- `"default"`: Preferences appear as default.
- `"locked"`: Preferences appear as default and can't be changed.
- `"user"`: Preferences appear as changed.
- `"clear"`: Value has no effect. Resets to factory defaults on each startup.

**Type:** `one of "default", "locked", "user", "clear"`

**Default:**

```nix
"locked"
```

**Declared in:** [nixos/modules/programs/thunderbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunderbird.nix)
