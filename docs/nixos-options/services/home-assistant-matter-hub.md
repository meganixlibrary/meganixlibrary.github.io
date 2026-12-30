---
title: "services.home-assistant-matter-hub"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.home-assistant-matter-hub"
license: "MIT"
options: 7
---

# services.home-assistant-matter-hub

## `services.home-assistant-matter-hub.enable`

Whether to enable home-assistant-matter-hub, a Matter bridge for Home Assistant.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant-matter-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant-matter-hub.nix)

## `services.home-assistant-matter-hub.package`

The home-assistant-matter-hub package to use.

**Type:** `package`

**Default:**

```nix
pkgs.home-assistant-matter-hub
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant-matter-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant-matter-hub.nix)

## `services.home-assistant-matter-hub.accessTokenFile`

Path to a file containing a Home Assistant long-lived access token. The file is loaded as a systemd credential and read into `HAMH_HOME_ASSISTANT_ACCESS_TOKEN` at service start.

**Type:** `absolute path not in the Nix store`

**Example:**

```nix
"/run/secrets/home-assistant-matter-hub-token"
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant-matter-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant-matter-hub.nix)

## `services.home-assistant-matter-hub.openFirewall`

Whether to open the Matter commissioning ports (UDP/TCP 5540) in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant-matter-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant-matter-hub.nix)

## `services.home-assistant-matter-hub.settings`

Configuration written to a JSON file and passed to `home-assistant-matter-hub start --config`. Keys use camelCase, matching the long-form CLI flags. See <https://riddix.github.io/home-assistant-matter-hub/getting-started/installation#23-configuration-options> for the full list of options.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  homeAssistantUrl = config.services.home-assistant.config.homeassistant.internal_url;
}
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant-matter-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant-matter-hub.nix)

## `services.home-assistant-matter-hub.settings.homeAssistantUrl`

HTTP URL of the Home Assistant instance to bridge.

**Type:** `string`

**Example:**

```nix
config.services.home-assistant.config.homeassistant.internal_url
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant-matter-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant-matter-hub.nix)

## `services.home-assistant-matter-hub.settings.httpPort`

Port the web interface listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8482
```

**Declared in:** [nixos/modules/services/home-automation/home-assistant-matter-hub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/home-assistant-matter-hub.nix)
