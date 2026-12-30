---
title: "services.librechat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.librechat"
license: "MIT"
options: 15
---

# services.librechat

## `services.librechat.enable`

Whether to enable the LibreChat server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.enableLocalDB`

Whether to enable a local mongodb instance.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.package`

The librechat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.librechat
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.credentials`

Environment variables which are loaded from the contents of files at a file paths, mainly used for secrets. See [LibreChat environment variables](https://www.librechat.ai/docs/configuration/dotenv). Alternatively you can use `services.librechat.credentialsFile` to define all the variables in a single file.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CREDS_KEY = "/run/secrets/creds_key";
}
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.credentialsFile`

Path to a file that contains environment variables. See [LibreChat environment variables](https://www.librechat.ai/docs/configuration/dotenv).

Example content of the file:

```
CREDS_KEY=6d6deb03cdfb27ea454f6b9ddd42494bdce4af25d50d8aee454ddce583690cc5
```

Alternatively you can use `services.librechat.credentials` to define the value of each variable in a separate file.

**Type:** `null or absolute path`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/run/secrets/librechat"
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.dataDir`

Absolute path for where the LibreChat server will use as its data directory to store logs, user uploads, and generated images.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/librechat"
```

**Example:**

```nix
"/persist/librechat"
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.env`

Environment variables that will be set for the service. See [LibreChat environment variables](https://www.librechat.ai/docs/configuration/dotenv).

**Type:** `open submodule of attribute set of (string or absolute path or (string or signed integer convertible to it) or (string or floating point number convertible to it) or (string or 16 bit unsigned integer; between 0 and 65535 (both inclusive) convertible to it) or (string or boolean convertible to it))`

**Example:**

```nix
{
  ALLOW_REGISTRATION = true;
  CONSOLE_JSON_STRING_LENGTH = 255;
  HOST = "0.0.0.0";
  PORT = 2309;
}
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.env.LIBRECHAT_LOG_DIR`

Logs will be saved into this directory. By default it is relative to `services.librechat.dataDir`.

**Type:** `string`

**Default:**

```nix
/var/lib/librechat/logs
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.env.PORT`

The value that will be passed to the PORT environment variable, telling LibreChat what to listen on.

**Type:** `string or 16 bit unsigned integer; between 0 and 65535 (both inclusive) convertible to it`

**Default:**

```nix
3080
```

**Example:**

```nix
2309
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.group`

The group to run the service as.

**Type:** `string`

**Default:**

```nix
"librechat"
```

**Example:**

```nix
"users"
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.meilisearch`

See [LibreChat search feature](https://www.librechat.ai/docs/features/search).

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.meilisearch.enable`

Whether to enable and configure Meilisearch locally for Librechat. You will manually need to set `services.meilisearch.masterKeyFile`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.openFirewall`

Whether to open the port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.settings`

A free-form attribute set that will be written to librechat.yaml. See the [LibreChat configuration options](https://www.librechat.ai/docs/configuration/librechat_yaml). You can use environment variables by wrapping them in \${}. Take care to escape the \$ character.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{
  version = "1.2.1";
}
```

**Example:**

```nix
{
  cache = true;
  endpoints = {
    custom = [
      {
        apiKey = "\${OPENROUTER_KEY}";
        baseURL = "https://openrouter.ai/api/v1";
        dropParams = [
          "stop"
        ];
        modelDisplayLabel = "OpenRouter";
        models = {
          default = [
            "meta-llama/llama-3-70b-instruct"
          ];
          fetch = true;
        };
        name = "OpenRouter";
        titleConvo = true;
        titleModule = "meta-llama/llama-3-70b-instruct";
      }
    ];
  };
  interface = {
    privacyPolicy = {
      externalUrl = "https://librechat.ai/privacy-policy";
      openNewTab = true;
    };
  };
  version = "1.2.1";
}
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)

## `services.librechat.user`

The user to run the service as.

**Type:** `string`

**Default:**

```nix
"librechat"
```

**Example:**

```nix
"alice"
```

**Declared in:** [nixos/modules/services/web-apps/librechat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/librechat.nix)
