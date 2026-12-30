---
title: "services.pangolin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pangolin"
license: "MIT"
options: 10
---

# services.pangolin

## `services.pangolin.enable`

Whether to enable Pangolin reverse proxy server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.package`

The fosrl-pangolin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fosrl-pangolin
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.baseDomain`

Your base fully qualified domain name (without any subdomains).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.dashboardDomain`

The domain where the application will be hosted. This is used for many things, including generating links. You can run Pangolin on a subdomain or root domain. Do not prefix with `http` or `https`.

**Type:** `string`

**Default:**

```nix
"pangolin.\${config.services.pangolin.baseDomain}"
```

**Example:**

```nix
"auth.example.com"
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.dataDir`

Path to variable state data directory for Pangolin.

**Type:** `string`

**Default:**

```nix
"/var/lib/pangolin"
```

**Example:**

```nix
"/srv/pangolin"
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.dnsProvider`

The DNS provider Traefik will request wildcard certificates from. See the [Traefik Documentation](https://doc.traefik.io/traefik/https/acme/#providers) for more information.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.environmentFile`

Path to a file containing sensitive environment variables for Pangolin. See the [Pangolin Documentation](https://docs.fossorial.io/Pangolin/Configuration/config) for more information. These will overwrite anything defined in the config. The file should contain environment-variable assignments like:

```
SERVER_SECRET=1234567890abc
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nixos/secrets/pangolin.env"
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.letsEncryptEmail`

An email address for SSL certificate registration with Let's Encrypt. This should be an email you have access to.

**Type:** `null or string`

**Default:**

```nix
config.security.acme.defaults.email
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.openFirewall`

Whether to enable opening TCP ports 80 and 443, and UDP ports 21820 and 51820 in the firewall for the Pangolin service(s).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.pangolin.settings`

Additional attributes to be merged with the configuration options and written to Pangolin's `config.yml` file.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  app.dashboard_url = "https://${config.services.pangolin.dashboardDomain}";
  domains.domain1 = {
    base_domain = cfg.baseDomain;
    prefer_wildcard_cert = false;
  };
  server = {
    external_port = 3000;
    internal_port = 3001;
    next_port = 3002;
    integration_port = 3003;
    # needs to be set, otherwise this fails silently
    # see https://github.com/fosrl/newt/issues/37
    internal_hostname = "localhost";
  };
  gerbil.base_endpoint = config.services.pangolin.dashboardDomain;
  flags = {
    disable_signup_without_invite = true;
    enable_integration_api = false;
  };
}
```

**Example:**

```nix
{
  app = {
    save_logs = true;
  };
  domains = {
    domain1 = {
      prefer_wildcard_cert = true;
    };
  };
  server = {
    external_port = 3007;
    internal_port = 3008;
  };
}
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)
