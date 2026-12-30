---
title: "services.elk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.elk"
license: "MIT"
options: 6
---

# services.elk

## `services.elk.enable`

Whether to enable Elk, a nimble Mastodon web client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/elk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/elk.nix)

## `services.elk.package`

The elk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.elk
```

**Declared in:** [nixos/modules/services/web-apps/elk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/elk.nix)

## `services.elk.openFirewall`

Whether to open the firewall for the specified port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/elk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/elk.nix)

## `services.elk.settings`

Environment variables for the Elk server process, see <https://github.com/elk-zone/elk/blob/main/nuxt.config.ts> for supported keys.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  NUXT_PUBLIC_DEFAULT_SERVER = "mastodon.social";
  PORT = 3000;
}
```

**Declared in:** [nixos/modules/services/web-apps/elk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/elk.nix)

## `services.elk.settings.HOST`

The address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/elk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/elk.nix)

## `services.elk.settings.PORT`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/elk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/elk.nix)
