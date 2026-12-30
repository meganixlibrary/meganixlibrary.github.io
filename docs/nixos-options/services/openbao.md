---
title: "services.openbao"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openbao"
license: "MIT"
options: 9
---

# services.openbao

## `services.openbao.enable`

Whether to enable OpenBao daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)

## `services.openbao.package`

The openbao package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openbao
```

**Example:**

```nix
pkgs.openbao.override { withUi = false; }
```

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)

## `services.openbao.extraArgs`

Additional arguments given to OpenBao.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)

## `services.openbao.plugins`

Plugins to register with OpenBao on startup, such as those in `pkgs.openbaoPlugins`.

Enable mounts with `-plugin-version=latest` so they follow plugin updates. Otherwise a mount pins the version that was used when it was enabled and has to be tuned after every update.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.openbaoPlugins.secrets-oauthapp ]
```

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)

## `services.openbao.settings`

Settings of OpenBao.

See [documentation](https://openbao.org/docs/configuration) for more details.

**Type:** `open submodule of (JSON value)`

**Example:**

```nix
{
  ui = true;

  listener.default = {
    type = "tcp";
    tls_acme_email = config.security.acme.defaults.email;
    tls_acme_domains = [ "example.com" ];
    tls_acme_disable_http_challenge = true;
  };

  cluster_addr = "http://127.0.0.1:8201";
  api_addr = "https://example.com";

  storage.raft.path = "/var/lib/openbao";
}
```

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)

## `services.openbao.settings.listener`

Configure a listener for responding to requests.

**Type:** `attribute set of (open submodule of (JSON value))`

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)

## `services.openbao.settings.listener.<name>.address`

The TCP address or UNIX socket path to listen on.

**Type:** `string`

**Default:**

```nix
if config.services.openbao.settings.listener.<name>.type == "unix" then "/run/openbao/openbao.sock" else "127.0.0.1:8200"
```

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)

## `services.openbao.settings.listener.<name>.type`

The listener type to enable.

**Type:** `one of "tcp", "unix"`

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)

## `services.openbao.settings.ui`

Whether to enable the OpenBao web UI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/openbao.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/openbao.nix)
