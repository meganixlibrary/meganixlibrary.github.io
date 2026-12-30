---
title: "services.dex"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dex"
license: "MIT"
options: 4
---

# services.dex

## `services.dex.enable`

Whether to enable the OpenID Connect and OAuth2 identity provider.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/dex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dex.nix)

## `services.dex.package`

The dex-oidc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dex-oidc
```

**Declared in:** [nixos/modules/services/web-apps/dex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dex.nix)

## `services.dex.environmentFile`

Environment file (see [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) "EnvironmentFile=" section for the syntax) to define variables for dex. This option can be used to safely include secret keys into the dex configuration.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/dex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dex.nix)

## `services.dex.settings`

The available options can be found in [the example configuration](https://github.com/dexidp/dex/blob/v2.46.1/config.yaml.dist).

It's also possible to refer to environment variables (defined in [services.dex.environmentFile](#servicesdexenvironmentfile)) using the syntax `$VARIABLE_NAME`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # External url
  issuer = "http://127.0.0.1:5556/dex";
  storage = {
    type = "postgres";
    config.host = "/var/run/postgres";
  };
  web = {
    http = "127.0.0.1:5556";
  };
  enablePasswordDB = true;
  staticClients = [
    {
      id = "oidcclient";
      name = "Client";
      redirectURIs = [ "https://example.com/callback" ];
      secretFile = "/etc/dex/oidcclient"; # The content of `secretFile` will be written into to the config as `secret`.
    }
  ];
}
```

**Declared in:** [nixos/modules/services/web-apps/dex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/dex.nix)
