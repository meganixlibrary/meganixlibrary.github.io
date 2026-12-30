---
title: "services.hyprwhspr-rs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hyprwhspr-rs"
license: "MIT"
options: 3
---

# services.hyprwhspr-rs

## `services.hyprwhspr-rs.enable`

Whether to enable hyprwhspr-rs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/hyprwhspr-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/hyprwhspr-rs.nix)

## `services.hyprwhspr-rs.package`

The hyprwhspr-rs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hyprwhspr-rs
```

**Declared in:** [nixos/modules/services/misc/hyprwhspr-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/hyprwhspr-rs.nix)

## `services.hyprwhspr-rs.environmentFile`

File containing API keys (GROQ_API_KEY, GEMINI_API_KEY) for remote transcription.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/hyprwhspr_secret_file"
```

**Declared in:** [nixos/modules/services/misc/hyprwhspr-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/hyprwhspr-rs.nix)
