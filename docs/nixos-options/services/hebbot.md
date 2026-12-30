---
title: "services.hebbot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hebbot"
license: "MIT"
options: 7
---

# services.hebbot

## `services.hebbot.enable`

Whether to enable hebbot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/hebbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hebbot.nix)

## `services.hebbot.package`

The hebbot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hebbot
```

**Declared in:** [nixos/modules/services/matrix/hebbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hebbot.nix)

## `services.hebbot.botPasswordFile`

A path to the password file for your bot.

Consider using a path that does not end up in your Nix store as it would be world readable.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/matrix/hebbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hebbot.nix)

## `services.hebbot.settings`

Configuration for Hebbot, see, for examples:

- <https://github.com/matrix-org/twim-config/blob/master/config.toml>
- <https://gitlab.gnome.org/Teams/Websites/thisweek.gnome.org/-/blob/main/hebbot/config.toml>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/hebbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hebbot.nix)

## `services.hebbot.templates.project`

A path to the Markdown file for the project template.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/matrix/hebbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hebbot.nix)

## `services.hebbot.templates.report`

A path to the Markdown file for the report template.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/matrix/hebbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hebbot.nix)

## `services.hebbot.templates.section`

A path to the Markdown file for the section template.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/matrix/hebbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hebbot.nix)
