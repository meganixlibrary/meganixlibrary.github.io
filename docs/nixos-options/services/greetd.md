---
title: "services.greetd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.greetd"
license: "MIT"
options: 5
---

# services.greetd

## `services.greetd.enable`

Whether to enable greetd, a minimal and flexible login manager daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/display-managers/greetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/greetd.nix)

## `services.greetd.package`

The greetd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.greetd
```

**Declared in:** [nixos/modules/services/display-managers/greetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/greetd.nix)

## `services.greetd.restart`

Whether to restart greetd when it terminates (e.g. on failure). This is usually desirable so a user can always log in, but should be disabled when using 'settings.initial_session' (autologin), because every greetd restart will trigger the autologin again.

**Type:** `boolean`

**Default:**

```nix
!(config.services.greetd.settings ? initial_session)
```

**Declared in:** [nixos/modules/services/display-managers/greetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/greetd.nix)

## `services.greetd.settings`

greetd configuration ([documentation](https://man.sr.ht/~kennylevinsen/greetd/)) as a Nix attribute set.

**Type:** `TOML value`

**Example:**

```nix
{
  default_session = {
    command = "${pkgs.greetd}/bin/agreety --cmd sway";
  };
}
```

**Declared in:** [nixos/modules/services/display-managers/greetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/greetd.nix)

## `services.greetd.useTextGreeter`

Whether the greeter uses text-based user interfaces (For example, tuigreet).

When set to true, some systemd service configuration will be adjusted to avoid systemd boot messages interrupt TUI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/display-managers/greetd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/display-managers/greetd.nix)
