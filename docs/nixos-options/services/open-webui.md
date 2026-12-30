---
title: "services.open-webui"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.open-webui"
license: "MIT"
options: 8
---

# services.open-webui

## `services.open-webui.enable`

Whether to enable Open-WebUI server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/open-webui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/open-webui.nix)

## `services.open-webui.package`

The open-webui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.open-webui
```

**Declared in:** [nixos/modules/services/misc/open-webui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/open-webui.nix)

## `services.open-webui.environment`

Extra environment variables for Open-WebUI. For more details see <https://docs.openwebui.com/reference/env-configuration>

**Type:** `attribute set of string`

**Default:**

```nix
{
  ANONYMIZED_TELEMETRY = "False";
  DO_NOT_TRACK = "True";
  SCARF_NO_ANALYTICS = "True";
}
```

**Example:**

```nix
''
  {
    OLLAMA_API_BASE_URL = "http://127.0.0.1:11434";
    # Disable authentication
    WEBUI_AUTH = "False";
  }
''
```

**Declared in:** [nixos/modules/services/misc/open-webui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/open-webui.nix)

## `services.open-webui.environmentFile`

Environment file to be passed to the systemd service. Useful for passing secrets to the service to prevent them from being world-readable in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/openWebuiSecrets"
```

**Declared in:** [nixos/modules/services/misc/open-webui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/open-webui.nix)

## `services.open-webui.host`

The host address which the Open-WebUI server HTTP interface listens to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/open-webui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/open-webui.nix)

## `services.open-webui.openFirewall`

Whether to open the firewall for Open-WebUI. This adds `services.open-webui.port` to `networking.firewall.allowedTCPPorts`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/open-webui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/open-webui.nix)

## `services.open-webui.port`

Which port the Open-WebUI server listens to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
11111
```

**Declared in:** [nixos/modules/services/misc/open-webui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/open-webui.nix)

## `services.open-webui.stateDir`

State directory of Open-WebUI.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/open-webui"
```

**Example:**

```nix
"/home/foo"
```

**Declared in:** [nixos/modules/services/misc/open-webui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/open-webui.nix)
