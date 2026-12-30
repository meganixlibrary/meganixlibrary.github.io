---
title: "services.zitadel"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zitadel"
license: "MIT"
options: 16
---

# services.zitadel

## `services.zitadel.enable`

Whether to enable ZITADEL, a user and identity access management platform.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.package`

The ZITADEL package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zitadel
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.extraSettingsPaths`

A list of paths to extra settings files. These will override the values set in [settings](#serviceszitadelsettings). Useful if you want to keep sensitive secrets out of the Nix store.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.extraStepsPaths`

A list of paths to extra steps files. These will override the values set in [steps](#serviceszitadelsteps). Useful if you want to keep sensitive secrets out of the Nix store.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.group`

The group to run ZITADEL under.

**Type:** `string`

**Default:**

```nix
"zitadel"
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.masterKeyFile`

Path to a file containing a master encryption key for ZITADEL. The key must be 32 bytes.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.openFirewall`

Whether to open the port specified in `listenPort` in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.settings`

Contents of the runtime configuration file. See <https://zitadel.com/docs/self-hosting/manage/configure> for more details.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Port = 8123;
  ExternalDomain = "example.com";
  TLS = {
    CertPath = "/path/to/cert.pem";
    KeyPath = "/path/to/cert.key";
  };
  Database.cockroach.Host = "db.example.com";
};
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.settings.Port`

The port that ZITADEL listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.settings.TLS.Cert`

The TLS certificate, as a base64-encoded string.

Note that the contents of this option will be added to the Nix store as world-readable plain text. Set [CertPath](#serviceszitadelsettingstlscertpath) instead if this is undesired.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.settings.TLS.CertPath`

Path to the TLS certificate.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.settings.TLS.Key`

The TLS certificate private key, as a base64-encoded string.

Note that the contents of this option will be added to the Nix store as world-readable plain text. Set [KeyPath](#serviceszitadelsettingstlskeypath) instead if this is undesired.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.settings.TLS.KeyPath`

Path to the TLS certificate private key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.steps`

Contents of the database initialization config file. See <https://zitadel.com/docs/self-hosting/manage/configure> for more details.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  FirstInstance = {
    InstanceName = "Example";
    Org.Human = {
      UserName = "foobar";
      FirstName = "Foo";
      LastName = "Bar";
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.tlsMode`

The TLS mode to use. Options are:

- enabled: ZITADEL accepts HTTPS connections directly. You must configure TLS if this option is selected.
- external: ZITADEL forces HTTPS connections, with TLS terminated at a reverse proxy.
- disabled: ZITADEL accepts HTTP connections only. Should only be used for testing.

**Type:** `one of "external", "enabled", "disabled"`

**Default:**

```nix
"external"
```

**Example:**

```nix
"enabled"
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)

## `services.zitadel.user`

The user to run ZITADEL under.

**Type:** `string`

**Default:**

```nix
"zitadel"
```

**Declared in:** [nixos/modules/services/web-apps/zitadel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zitadel.nix)
