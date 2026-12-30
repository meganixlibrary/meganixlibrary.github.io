---
title: "services.litellm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.litellm"
license: "MIT"
options: 14
---

# services.litellm

## `services.litellm.enable`

Whether to enable LiteLLM server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.package`

The litellm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.litellm
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.environment`

Extra environment variables for LiteLLM.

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
    NO_DOCS="True";
  }
''
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.environmentFile`

Environment file to be passed to the systemd service. Useful for passing secrets to the service to prevent them from being world-readable in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/liteLLMSecrets"
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.host`

The host address which the LiteLLM server HTTP interface listens to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.openFirewall`

Whether to open the firewall for LiteLLM. This adds `services.litellm.port` to `networking.firewall.allowedTCPPorts`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.port`

Which port the LiteLLM server listens to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
11111
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.settings`

Configuration for LiteLLM. See <https://docs.litellm.ai/docs/proxy/configs> for more.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.settings.environment_variables`

Environment variables to pass to the Lite

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.settings.general_settings`

LiteLLM Server settings

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.settings.litellm_settings`

LiteLLM Module settings

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.settings.model_list`

List of supported models on the server, with model-specific configs.

**Type:** `YAML 1.1 value`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.settings.router_settings`

LiteLLM Router settings

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)

## `services.litellm.stateDir`

State directory of LiteLLM.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/litellm"
```

**Example:**

```nix
"/home/foo"
```

**Declared in:** [nixos/modules/services/misc/litellm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/litellm.nix)
