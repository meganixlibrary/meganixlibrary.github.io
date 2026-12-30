---
title: "services.opencloud"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opencloud"
license: "MIT"
options: 13
---

# services.opencloud

## `services.opencloud.enable`

Whether to enable OpenCloud.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.package`

The opencloud package to use. OpenCloud has 2 release cycles, explained on https://docs.opencloud.eu/docs/admin/resources/lifecycle.

Use `pkgs.opencloud` package for the rolling release (every 3 weeks). Use `pkgs.opencloud-production` package for the production release (about every 6 months).

OpenCloud does not support downgrading existing installations. Switching from `pkgs.opencloud` to `pkgs.opencloud-production` is considered a downgrade.

**Type:** `package`

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.address`

Web server bind address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.environment`

Extra environment variables to set for the service.

Use this to set configuration that may affect multiple microservices.

Set `OC_INSECURE = "false"` if you want OpenCloud to terminate TLS.

Configuration provided here will override `settings`.

**Type:** `attribute set of string`

**Default:**

```nix
{
  OC_INSECURE = "true";
}
```

**Example:**

```nix
{
  OC_INSECURE = "false";
  OC_LOG_LEVEL = "error";
}
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.environmentFile`

An environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Use this to inject secrets, e.g. database or auth credentials out of band.

Configuration provided here will override `settings` and `environment`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/opencloud.env"
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.group`

The group to run OpenCloud under. By default, a group named `opencloud` will be created.

**Type:** `string`

**Default:**

```nix
"opencloud"
```

**Example:**

```nix
"mycloud"
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.idpWebPackage`

The idp-web package to use.

**Type:** `package`

**Default:**

```nix
"config.services.opencloud.package.idp-web"
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.port`

Web server port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9200
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.settings`

Additional YAML configuration for OpenCloud services.

Every item in this attrset will be mapped to a .yaml file in /etc/opencloud.

The possible config options are currently not well documented, see source code: https://github.com/opencloud-eu/opencloud/blob/main/pkg/config/config.go

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  proxy = {
    auto_provision_accounts = true;
    oidc = {
      rewrite_well_known = true;
    };
    role_assignment = {
      driver = "oidc";
      oidc_role_mapper = {
        role_claim = "opencloud_roles";
      };
    };
  };
  web = {
    web = {
      config = {
        oidc = {
          scope = "openid profile email opencloud_roles";
        };
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.stateDir`

OpenCloud data directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/opencloud"
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.url`

Web interface root public URL, including scheme and port (if non-default).

**Type:** `string`

**Default:**

```nix
"https://localhost:9200"
```

**Example:**

```nix
"https://cloud.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.user`

The user to run OpenCloud as. By default, a user named `opencloud` will be created whose home directory is [`services.opencloud.stateDir`](#servicesopencloudstatedir).

**Type:** `string`

**Default:**

```nix
"opencloud"
```

**Example:**

```nix
"mycloud"
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)

## `services.opencloud.webPackage`

The web package to use.

**Type:** `package`

**Default:**

```nix
"config.services.opencloud.package.web"
```

**Declared in:** [nixos/modules/services/web-apps/opencloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/opencloud.nix)
