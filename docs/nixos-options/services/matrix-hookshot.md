---
title: "services.matrix-hookshot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.matrix-hookshot"
license: "MIT"
options: 6
---

# services.matrix-hookshot

## `services.matrix-hookshot.enable`

Whether to enable matrix-hookshot, a bridge between Matrix and project management services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/hookshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hookshot.nix)

## `services.matrix-hookshot.package`

The matrix-hookshot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.matrix-hookshot
```

**Declared in:** [nixos/modules/services/matrix/hookshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hookshot.nix)

## `services.matrix-hookshot.registrationFile`

Appservice registration file. As it contains secret tokens, you may not want to add this to the publicly readable Nix store.

**Type:** `absolute path`

**Example:**

```nix
pkgs.writeText "matrix-hookshot-registration" \'\'
  id: matrix-hookshot
  as_token: aaaaaaaaaa
  hs_token: aaaaaaaaaa
  namespaces:
    rooms: []
    users:
      - regex: "@_webhooks_.*:foobar"
        exclusive: true

  sender_localpart: hookshot
  url: "http://localhost:9993"
  rate_limited: false
  \'\'
```

**Declared in:** [nixos/modules/services/matrix/hookshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hookshot.nix)

## `services.matrix-hookshot.serviceDependencies`

List of Systemd services to require and wait for when starting the application service, such as the Matrix homeserver if it's running on the same host.

**Type:** `list of string`

**Default:**

```nix
lib.optional config.services.matrix-synapse.enable config.services.matrix-synapse.serviceUnit
```

**Declared in:** [nixos/modules/services/matrix/hookshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hookshot.nix)

## `services.matrix-hookshot.settings`

`config.yml` configuration as a Nix attribute set.

For details please see the [documentation](https://matrix-org.github.io/matrix-hookshot/latest/setup/sample-configuration.html).

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bridge = {
    bindAddress = "127.0.0.1";
    domain = "example.com";
    mediaUrl = "https://example.com";
    port = 9993;
    url = "http://localhost:8008";
  };
  listeners = [
    {
      bindAddress = "0.0.0.0";
      port = 9000;
      resources = [
        "webhooks"
      ];
    }
    {
      bindAddress = "localhost";
      port = 9001;
      resources = [
        "metrics"
        "provisioning"
      ];
    }
  ];
}
```

**Declared in:** [nixos/modules/services/matrix/hookshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hookshot.nix)

## `services.matrix-hookshot.settings.passFile`

A passkey used to encrypt tokens stored inside the bridge. File will be generated if not found.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/matrix-hookshot/passkey.pem"
```

**Declared in:** [nixos/modules/services/matrix/hookshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/hookshot.nix)
