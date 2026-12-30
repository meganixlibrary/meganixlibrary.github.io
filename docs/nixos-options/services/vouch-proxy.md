---
title: "services.vouch-proxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vouch-proxy"
license: "MIT"
options: 18
---

# services.vouch-proxy

## `services.vouch-proxy.enable`

Whether to enable vouch-proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.package`

The vouch-proxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vouch-proxy
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.clients`

Set of oauth2 clients. A vouch-proxy systemd unit with the name of the client will be run for every client in this set. Each of these sets should at least define the `port` attribute that defines the port this client's specific vouch-proxy instance listens on.

If `configureNginx` is set to `true`, the `domain` attribute defining the name of the nginx virtualHost (`services.nginx.virtualHost.<name>`) that this client is running under should also be set.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.clients.<name>.domain`

The domain of the nginx.virtualHost this client is running under. This should match the corresponding attribute name in `services.nginx.virtualHost.<name>`.

**Type:** `string`

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.clients.<name>.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

The environment variables defined therein are passed to the vouch-proxy instance protecting this client. You can use environment variables to pass secrets to the service without adding them to the world-redable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.clients.<name>.port`

The port the vouch-proxy instance protecting this client is listening on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.clients.<name>.settings`

Free-form settings written to the `config.yml` file used by vouch-proxy. These settings override the global settings set in `services.vouch-proxy.settings` for this specific client. A sample config can be found at <https://github.com/vouch/vouch-proxy/blob/master/config/config.yml_example>.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.clients.<name>.settings.vouch.domains`

Explicit list of domains protected by this vouch-proxy instance. Each \$domain in this list must serve the url `https://vouch.$domain`.

If left empty, anyone who can authenticate with the configured provider will be accepted.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.configureNginx`

Automatic configuration of `services.nginx.virtualHosts.${services.vouch-proxy.clients.<name>.domain}` to use vouch-proxy, for every client defined in `services.vouch-proxy.clients`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.group`

The unix group all vouch-proxy instances run as.

**Type:** `string`

**Default:**

```nix
"vouch-proxy"
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.kanidmDomain`

If kanidm is used as an oauth2 provider, this can be set to the domain kanidm manages. From this setting, `settings.oauth.auth_url`, `settings.oauth.token_url` and `settings.oauth.user_info_url` are set accordingly for every client.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.settings`

Free-form settings written to the `config.yml` file used by vouch-proxy. These settings will be used globally for all clients running behind vouch-proxy. A sample config can be found at <https://github.com/vouch/vouch-proxy/blob/master/config/config.yml_example>.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.settings.oauth.code_challenge_method`

PKCE method if enabled, S256 is currently supported.

**Type:** `string`

**Default:**

```nix
"S256"
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.settings.oauth.provider`

The oauth2 provider to use.

**Type:** `one of "adfs", "google", "github", "indieauth", "oidc"`

**Default:**

```nix
"oidc"
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.settings.oauth.scopes`

List of oauth2 scopes requested by vouch-proxy.

**Type:** `list of string`

**Default:**

```nix
[
  "openid"
  "email"
]
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.settings.vouch.document_root`

The location within every client's host where its corresponding vouch-proxy is served.

**Type:** `string`

**Default:**

```nix
"/vouch"
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.settings.vouch.listen`

The address vouch-proxy listens on.

**Type:** `string`

**Default:**

```nix
"[::1]"
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)

## `services.vouch-proxy.user`

The unix user all vouch-proxy instances run as.

**Type:** `string`

**Default:**

```nix
"vouch-proxy"
```

**Declared in:** [nixos/modules/services/security/vouch-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vouch-proxy.nix)
