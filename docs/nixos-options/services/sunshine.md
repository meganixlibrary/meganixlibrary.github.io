---
title: "services.sunshine"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sunshine"
license: "MIT"
options: 10
---

# services.sunshine

## `services.sunshine.enable`

Whether to enable Sunshine, a self-hosted game stream host for Moonlight.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.package`

The sunshine package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sunshine
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.applications`

Configuration for applications to be exposed to Moonlight. If this is set, no configuration is possible from the web UI, and must be by the `settings` option.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  env = {
    PATH = "$(PATH):$(HOME)/.local/bin";
  };
  apps = [
    {
      name = "1440p Desktop";
      prep-cmd = [
        {
          do = "${pkgs.kdePackages.libkscreen}/bin/kscreen-doctor output.DP-4.mode.2560x1440@144";
          undo = "${pkgs.kdePackages.libkscreen}/bin/kscreen-doctor output.DP-4.mode.3440x1440@144";
        }
      ];
      exclude-global-prep-cmd = "false";
      auto-detach = "true";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.applications.apps`

Applications to be exposed to Moonlight.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.applications.env`

Environment variables to be set for the applications.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.autoStart`

Whether sunshine should be started automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.capSysAdmin`

Whether to give the Sunshine binary CAP_SYS_ADMIN, required for DRM/KMS screen capture.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.openFirewall`

Whether to automatically open ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.settings`

Settings to be rendered into the configuration file. If this is set, no configuration is possible from the web UI.

See <https://docs.lizardbyte.dev/projects/sunshine/latest/md_docs_2configuration.html> for syntax.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  sunshine_name = "nixos";
}
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)

## `services.sunshine.settings.port`

Base port -- others used are offset from this one, see <https://docs.lizardbyte.dev/projects/sunshine/latest/md_docs_2configuration.html#port> for details.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
47989
```

**Declared in:** [nixos/modules/services/networking/sunshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sunshine.nix)
