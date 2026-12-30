---
title: "services.moonshine"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.moonshine"
license: "MIT"
options: 7
---

# services.moonshine

## `services.moonshine.enable`

Whether to enable Moonshine, a headless game streaming server for Moonlight clients.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/moonshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/moonshine.nix)

## `services.moonshine.package`

The moonshine package to use.

**Type:** `package`

**Default:**

```nix
pkgs.moonshine
```

**Declared in:** [nixos/modules/services/networking/moonshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/moonshine.nix)

## `services.moonshine.environment`

Environment variables set for Moonshine.

> **Note:** Those are not inherited by launched applications.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MESA_VK_DEVICE_SELECT = "10de:25a2!";
}
```

**Declared in:** [nixos/modules/services/networking/moonshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/moonshine.nix)

## `services.moonshine.extraPackages`

Packages added to the service's `PATH` for applications launched by Moonshine.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.steam ]
```

**Declared in:** [nixos/modules/services/networking/moonshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/moonshine.nix)

## `services.moonshine.firewallInterfaces`

Network interfaces on which to open the Moonlight/GameStream ports. The ports are not opened when this list is empty. Moonshine is not designed for use on public networks. Do not expose Moonshine ports directly to the internet. See https://github.com/hgaiser/moonshine#security

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tailscale0"
  "wg0"
]
```

**Declared in:** [nixos/modules/services/networking/moonshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/moonshine.nix)

## `services.moonshine.settings`

Moonshine configuration, generated as a TOML file in the Nix store. See <https://github.com/hgaiser/moonshine/blob/main/moonshine-core/src/config.rs> for the available settings and <https://github.com/hgaiser/moonshine#configuration> for some examples.

Do not leave this option empty: Moonshine's upstream defaults configure Steam at `/usr/bin/steam`, which does not exist on NixOS. Define at least `application` with an executable in the Nix store, as shown in the example. Setting `application` explicitly is sufficient; `application_scanners` may be omitted.

Moonshine stores `cert.pem` and `key.pem` in `~/.config/moonshine/`, and paired-client state in `~/.local/share/moonshine/state.toml` for the configured user.

Since the service runs without a desktop session, its notification action cannot reliably open the pairing page. Pair clients by visiting `http://<host>:47989/pin` in a browser instead.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  name = "my-desktop";
  address = "0.0.0.0";
  application = [
    {
      title = "Steam";
      command = [ "steam" "steam://open/bigpicture" ];
    }
  ];
  application_scanner = [
    {
      type = "steam";
      library = "$HOME/.local/share/Steam";
      command = [ "steam" "-bigpicture" "steam://rungameid/{game_id}" ];
    }
  ];
}
```

**Declared in:** [nixos/modules/services/networking/moonshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/moonshine.nix)

## `services.moonshine.user`

User under which to run Moonshine. The user must be declared separately in [`users.users`](../users/users.md#usersusers-1). Lingering is enabled automatically so the server can run without an active login session.

**Type:** `non-empty string`

**Example:**

```nix
"alice"
```

**Declared in:** [nixos/modules/services/networking/moonshine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/moonshine.nix)
