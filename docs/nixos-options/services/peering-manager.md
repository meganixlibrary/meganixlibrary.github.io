---
title: "services.peering-manager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.peering-manager"
license: "MIT"
options: 13
---

# services.peering-manager

## `services.peering-manager.enable`

Enable Peering Manager.

This module requires a reverse proxy that serves `/static` separately. See this [example](https://github.com/peering-manager/contrib/blob/main/nginx.conf) on how to configure this.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.enableLdap`

Enable LDAP-Authentication for Peering Manager.

This requires a configuration file being pass through `ldapConfigPath`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.enableScheduledTasks`

Set up [scheduled tasks](https://peering-manager.readthedocs.io/en/stable/setup/8-scheduled-tasks/)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets may be passed to the service without adding them to the world-readable Nix store, by specifying placeholder variables as the option value in Nix and setting these variables accordingly in the environment file.

```
  # snippet of peering-manager-related config
  services.peering-manager.settings.SOCIAL_AUTH_OIDC_SECRET = "$PM_OIDC_SECRET";
```

```
  # content of the environment file
  PM_OIDC_SECRET=topsecret
```

Note that this file needs to be available on the host on which `peering-manager` is running.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/peering-manager.env"
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.extraConfig`

Additional lines of configuration appended to the `configuration.py`. See the [documentation](https://peering-manager.readthedocs.io/en/stable/configuration/optional-settings/) for more possible options.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.ldapConfigPath`

Path to the Configuration-File for LDAP-Authentication, will be loaded as `ldap_config.py`. See the [documentation](https://peering-manager.readthedocs.io/en/stable/setup/6-ldap/#configuration) for possible options.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.listenAddress`

Address the server will listen on.

**Type:** `string`

**Default:**

```nix
"[::1]"
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.peeringdbApiKeyFile`

Path to a file containing the PeeringDB API key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.plugins`

List of plugin packages to install.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
python3Packages: with python3Packages; [];
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.port`

Port the server will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8001
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.secretKeyFile`

Path to a file containing the secret key.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.settings`

Configuration options to set in `configuration.py`. See the [documentation](https://peering-manager.readthedocs.io/en/stable/configuration/optional-settings/) for more possible options.

**Type:** `open submodule of attribute set of (Python value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)

## `services.peering-manager.settings.ALLOWED_HOSTS`

A list of valid fully-qualified domain names (FQDNs) and/or IP addresses that can be used to reach the peering manager service.

**Type:** `list of string`

**Default:**

```nix
[
  "*"
]
```

**Declared in:** [nixos/modules/services/web-apps/peering-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peering-manager.nix)
