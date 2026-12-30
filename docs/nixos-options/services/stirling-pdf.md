---
title: "services.stirling-pdf"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.stirling-pdf"
license: "MIT"
options: 4
---

# services.stirling-pdf

## `services.stirling-pdf.enable`

Whether to enable the stirling-pdf service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stirling-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stirling-pdf.nix)

## `services.stirling-pdf.package`

The stirling-pdf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stirling-pdf
```

**Declared in:** [nixos/modules/services/web-apps/stirling-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stirling-pdf.nix)

## `services.stirling-pdf.environment`

Environment variables for the stirling-pdf app. See <https://docs.stirlingpdf.com/Configuration/> for available options.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  INSTALL_BOOK_AND_ADVANCED_HTML_OPS = true;
  SERVER_PORT = 8080;
}
```

**Declared in:** [nixos/modules/services/web-apps/stirling-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stirling-pdf.nix)

## `services.stirling-pdf.environmentFiles`

Files containing additional environment variables to pass to Stirling PDF. Secrets should be added in environmentFiles instead of environment.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/stirling-pdf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stirling-pdf.nix)
