---
title: "services.authelia"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.authelia"
license: "MIT"
options: 25
---

# services.authelia

## `services.authelia.instances`

Multi-domain protection currently requires multiple instances of Authelia. If you don't require multiple instances of Authelia you can define just the one.

<https://www.authelia.com/roadmap/active/multi-domain-protection/>

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    main = {
      enable = true;
      secrets.storageEncryptionKeyFile = "/etc/authelia/storageEncryptionKeyFile";
      secrets.jwtSecretFile = "/etc/authelia/jwtSecretFile";
      settings = {
        theme = "light";
        default_2fa_method = "totp";
        log.level = "debug";
        server.disable_healthcheck = true;
      };
    };
    preprod = {
      enable = false;
      secrets.storageEncryptionKeyFile = "/mnt/pre-prod/authelia/storageEncryptionKeyFile";
      secrets.jwtSecretFile = "/mnt/pre-prod/jwtSecretFile";
      settings = {
        theme = "dark";
        default_2fa_method = "webauthn";
        server.host = "0.0.0.0";
      };
    };
    test.enable = true;
    test.secrets.manual = true;
    test.settings.theme = "grey";
    test.settings.server.disable_healthcheck = true;
    test.settingsFiles = [ "/mnt/test/authelia" "/mnt/test-authelia.conf" ];
    };
  }
''
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.enable`

Whether to enable Authelia instance.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.package`

The authelia package to use.

**Type:** `package`

**Default:**

```nix
pkgs.authelia
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.environmentVariables`

Additional environment variables to provide to authelia. If you are providing secrets please consider the options under `services.authelia.<instance>.secrets` or make sure you use the `_FILE` suffix. If you provide the raw secret rather than the location of a secret file that secret will be preserved in the nix store. For more details: <https://www.authelia.com/configuration/methods/secrets/>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.group`

The name of the group for this authelia instance.

**Type:** `string`

**Default:**

```nix
if name == "" then "authelia" else "authelia-${name}"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.name`

Name is used as a suffix for the service name, user, and group. By default it takes the value you use for `<instance>` in: `services.authelia.instances.<instance>`

When set to the empty string `""`, the service name, user, and group will be just `authelia` without a suffix.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.secrets`

It is recommended you keep your secrets separate from the configuration. It's especially important to keep the raw secrets out of your nix configuration, as the values will be preserved in your nix store. This attribute allows you to configure the location of secret files to be loaded at runtime.

<https://www.authelia.com/configuration/methods/secrets/>

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.secrets.jwtSecretFile`

Path to your JWT secret used during identity verificaton.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.secrets.manual`

Configuring authelia's secret files via the secrets attribute set is intended to be convenient and help catch cases where values are required to run at all. If a user wants to set these values themselves and bypass the validation they can set this value to true.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.secrets.oidcHmacSecretFile`

Path to your HMAC secret used to sign OIDC JWTs.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.secrets.oidcIssuerPrivateKeyFile`

Path to your private key file used to encrypt OIDC JWTs.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.secrets.sessionSecretFile`

Path to your session secret. Only used when redis is used as session storage.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.secrets.storageEncryptionKeyFile`

Path to your storage encryption key.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings`

Your Authelia config.yml as a Nix attribute set. There are several values that are defined and documented in nix such as `default_2fa_method`, but additional items can also be included.

<https://github.com/authelia/authelia/blob/master/config.template.yml>

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    theme = "light";
    default_2fa_method = "totp";
    log.level = "debug";
    server.disable_healthcheck = true;
  }
''
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.default_2fa_method`

Default 2FA method for new users and fallback for preferred but disabled methods.

**Type:** `one of "", "totp", "webauthn", "mobile_push"`

**Default:**

```nix
""
```

**Example:**

```nix
"webauthn"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.log.file_path`

File path where the logs will be written. If not set logs are written to stdout.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/log/authelia/authelia.log"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.log.format`

Format the logs are written as.

**Type:** `one of "json", "text"`

**Default:**

```nix
"json"
```

**Example:**

```nix
"text"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.log.keep_stdout`

Whether to also log to stdout when a `file_path` is defined.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.log.level`

Level of verbosity for logs.

**Type:** `one of "trace", "debug", "info", "warn", "error"`

**Default:**

```nix
"debug"
```

**Example:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.server.address`

The address to listen on.

**Type:** `string`

**Default:**

```nix
"tcp://:9091/"
```

**Example:**

```nix
"unix:///var/run/authelia.sock?path=authelia&umask=0117"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.telemetry.metrics.enabled`

Enable Metrics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.telemetry.metrics.address`

The address to listen on for metrics. This should be on a different port to the main `server.port` value.

**Type:** `string`

**Default:**

```nix
"tcp://127.0.0.1:9959"
```

**Example:**

```nix
"tcp://0.0.0.0:8888"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settings.theme`

The theme to display.

**Type:** `one of "light", "dark", "grey", "auto"`

**Default:**

```nix
"light"
```

**Example:**

```nix
"dark"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.settingsFiles`

Here you can provide authelia with configuration files or directories. It is possible to give authelia multiple files and use the nix generated configuration file set via `services.authelia.<instance>.settings`.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/etc/authelia/config.yml"
  "/etc/authelia/access-control.yml"
  "/etc/authelia/config/"
]
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)

## `services.authelia.instances.<name>.user`

The name of the user for this authelia instance.

**Type:** `string`

**Default:**

```nix
if name == "" then "authelia" else "authelia-${name}"
```

**Declared in:** [nixos/modules/services/security/authelia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/authelia.nix)
