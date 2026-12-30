---
title: "services.firezone"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.firezone"
license: "MIT"
options: 70
---

# services.firezone

## `services.firezone.gateway.enable`

Whether to enable the firezone gateway.

You have to manually masquerade and forward traffic from the tun-firezone interface to your resource! Refer to the [upstream setup script](https://github.com/firezone/firezone/blob/8c7c0a9e8e33ae790aeb75fdb5a15432c2870b79/scripts/gateway-systemd-install.sh#L154-L168) for a list of iptable commands.

See the firezone nixos test in this repository for an nftables based example.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gateway.nix)

## `services.firezone.gateway.enableTelemetry`

Whether to enable telemetry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gateway.nix)

## `services.firezone.gateway.package`

The firezone-gateway package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firezone-gateway
```

**Declared in:** [nixos/modules/services/networking/firezone/gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gateway.nix)

## `services.firezone.gateway.apiUrl`

The URL of your firezone server's API. This should be the same as your server's setting for `services.firezone.server.settings.api.externalUrl`, but with `wss://` instead of `https://`.

**Type:** `string matching the pattern ^wss://.+/$`

**Example:**

```nix
"wss://firezone.example.com/api/"
```

**Declared in:** [nixos/modules/services/networking/firezone/gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gateway.nix)

## `services.firezone.gateway.logLevel`

The log level for the firezone application. See [RUST_LOG](https://docs.rs/env_logger/latest/env_logger/#enabling-logging) for the format.

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/firezone/gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gateway.nix)

## `services.firezone.gateway.name`

The name of this gateway as shown in firezone

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/firezone/gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gateway.nix)

## `services.firezone.gateway.tokenFile`

A file containing the firezone gateway token. Do not use a nix-store path here as it will make the token publicly readable!

This file will be passed via systemd credentials, it should only be accessible by the root user.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/firezone-gateway-token"
```

**Declared in:** [nixos/modules/services/networking/firezone/gateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gateway.nix)

## `services.firezone.gui-client.enable`

Whether to enable the firezone gui client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/gui-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gui-client.nix)

## `services.firezone.gui-client.package`

The firezone-gui-client package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firezone-gui-client
```

**Declared in:** [nixos/modules/services/networking/firezone/gui-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gui-client.nix)

## `services.firezone.gui-client.allowedUsers`

All listed users will become part of the `firezone-client` group so they can control the tunnel service. This is a convenience option.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firezone/gui-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gui-client.nix)

## `services.firezone.gui-client.logLevel`

The log level for the firezone application. See [RUST_LOG](https://docs.rs/env_logger/latest/env_logger/#enabling-logging) for the format.

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/firezone/gui-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gui-client.nix)

## `services.firezone.gui-client.name`

The name of this client as shown in firezone

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/firezone/gui-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/gui-client.nix)

## `services.firezone.headless-client.enable`

Whether to enable the firezone headless client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/headless-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/headless-client.nix)

## `services.firezone.headless-client.enableTelemetry`

Whether to enable telemetry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/headless-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/headless-client.nix)

## `services.firezone.headless-client.package`

The firezone-headless-client package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firezone-headless-client
```

**Declared in:** [nixos/modules/services/networking/firezone/headless-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/headless-client.nix)

## `services.firezone.headless-client.apiUrl`

The URL of your firezone server's API. This should be the same as your server's setting for `services.firezone.server.settings.api.externalUrl`, but with `wss://` instead of `https://`.

**Type:** `string matching the pattern ^wss://.+/$`

**Example:**

```nix
"wss://firezone.example.com/api/"
```

**Declared in:** [nixos/modules/services/networking/firezone/headless-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/headless-client.nix)

## `services.firezone.headless-client.logLevel`

The log level for the firezone application. See [RUST_LOG](https://docs.rs/env_logger/latest/env_logger/#enabling-logging) for the format.

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/firezone/headless-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/headless-client.nix)

## `services.firezone.headless-client.name`

The name of this client as shown in firezone

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/firezone/headless-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/headless-client.nix)

## `services.firezone.headless-client.tokenFile`

A file containing the firezone client token. Do not use a nix-store path here as it will make the token publicly readable!

This file will be passed via systemd credentials, it should only be accessible by the root user.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/firezone-client-token"
```

**Declared in:** [nixos/modules/services/networking/firezone/headless-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/headless-client.nix)

## `services.firezone.relay.enable`

Whether to enable the firezone relay server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.enableTelemetry`

Whether to enable telemetry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.package`

The firezone-relay package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firezone-relay
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.apiUrl`

The URL of your firezone server's API. This should be the same as your server's setting for `services.firezone.server.settings.api.externalUrl`, but with `wss://` instead of `https://`.

**Type:** `string matching the pattern ^wss://.+/$`

**Example:**

```nix
"wss://firezone.example.com/api/"
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.highestPort`

The highest port to use in TURN allocation

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
65535
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.logLevel`

The log level for the firezone application. See [RUST_LOG](https://docs.rs/env_logger/latest/env_logger/#enabling-logging) for the format.

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.lowestPort`

The lowest port to use in TURN allocation

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
49152
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.name`

The name of this gateway as shown in firezone

**Type:** `string`

**Example:**

```nix
"My relay"
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.openFirewall`

Opens up the main STUN port and the TURN allocation range.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.port`

The port to listen on for STUN messages

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3478
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.publicIpv4`

The public ipv4 address of this relay

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.publicIpv6`

The public ipv6 address of this relay

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.relay.tokenFile`

A file containing the firezone relay token. Do not use a nix-store path here as it will make the token publicly readable!

This file will be passed via systemd credentials, it should only be accessible by the root user.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/firezone-relay-token"
```

**Declared in:** [nixos/modules/services/networking/firezone/relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/relay.nix)

## `services.firezone.server.enable`

Whether to enable all Firezone components.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.enableLocalDB`

Whether to enable a local postgresql database for Firezone.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.api.enable`

Whether to enable the Firezone api server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.api.package`

The firezone-server-api package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firezone-server-api
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.api.address`

The address to listen on

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.api.externalUrl`

The external URL under which you will serve the api. You need to setup a reverse proxy for TLS termination, either with [`services.firezone.server.nginx.enable`](#servicesfirezoneservernginxenable) or manually.

**Type:** `string matching the pattern ^https://.+/$`

**Example:**

```nix
"https://firezone.example.com/api/"
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.api.port`

The port under which the api will be served locally

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8081
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.api.settings`

Environment variables for this component of the Firezone server. For a list of available variables, please refer to the [upstream definitions](https://github.com/firezone/firezone/blob/main/elixir/apps/domain/lib/domain/config/definitions.ex). Some variables like `OUTBOUND_EMAIL_ADAPTER_OPTS` require json values for which you can use `VAR = builtins.toJSON { /* ... */ }`.

This component will automatically inherit all variables defined via [`services.firezone.server.settings`](#servicesfirezoneserversettings) and [`services.firezone.server.settingsSecret`](#servicesfirezoneserversettingssecret), but which can be overwritten by this option.

**Type:** `open submodule of attribute set of (boolean or floating point number or signed integer or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.api.trustedProxies`

A list of trusted proxies

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.clusterHosts`

A list of components and their hosts that are part of this cluster. For a single-machine setup, the default value will be sufficient. This value will automatically set `ERLANG_CLUSTER_ADAPTER_CONFIG`.

The format is `<COMPONENT_NAME>@<HOSTNAME>`.

**Type:** `list of string`

**Default:**

```nix
[
  "api@localhost.localdomain"
  "web@localhost.localdomain"
  "domain@localhost.localdomain"
]
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.domain.enable`

Whether to enable the Firezone domain server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.domain.package`

The firezone-server-domain package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firezone-server-domain
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.domain.settings`

Environment variables for this component of the Firezone server. For a list of available variables, please refer to the [upstream definitions](https://github.com/firezone/firezone/blob/main/elixir/apps/domain/lib/domain/config/definitions.ex). Some variables like `OUTBOUND_EMAIL_ADAPTER_OPTS` require json values for which you can use `VAR = builtins.toJSON { /* ... */ }`.

This component will automatically inherit all variables defined via [`services.firezone.server.settings`](#servicesfirezoneserversettings) and [`services.firezone.server.settingsSecret`](#servicesfirezoneserversettingssecret), but which can be overwritten by this option.

**Type:** `open submodule of attribute set of (boolean or floating point number or signed integer or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.nginx.enable`

Whether to enable nginx virtualhost definition.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.openClusterFirewall`

Opens up the erlang distribution port of all enabled components to allow reaching the server cluster from the internet. You only need to set this if you are actually distributing your cluster across multiple machines.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settings`

Environment variables for the Firezone server. For a list of available variables, please refer to the [upstream definitions](https://github.com/firezone/firezone/blob/main/elixir/apps/domain/lib/domain/config/definitions.ex). Some variables like `OUTBOUND_EMAIL_ADAPTER_OPTS` require json values for which you can use `VAR = builtins.toJSON { /* ... */ }`.

Each component has an additional `settings` option which allows you to override specific variables passed to that component.

**Type:** `open submodule of attribute set of (boolean or floating point number or signed integer or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settingsSecret`

This is a convenience option which allows you to set secret values for environment variables by specifying a file which will contain the value at runtime. Before starting the server, the content of each file will be loaded into the respective environment variable.

Otherwise, this option is equivalent to [`services.firezone.server.settings`](#servicesfirezoneserversettings). Refer to the settings option for more information regarding the actual variables and how filtering rules are applied for each component.

**Type:** `open submodule of attribute set of absolute path`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settingsSecret.COOKIE_ENCRYPTION_SALT`

A file containing a unique base64 encoded secret for the `COOKIE_ENCRYPTION_SALT`. All Firezone components in your cluster must use the same value.

If this is `null`, a shared value will automatically be generated on startup and used for all components on this machine. You do not need to set this except when you spread your cluster over multiple hosts.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settingsSecret.COOKIE_SIGNING_SALT`

A file containing a unique base64 encoded secret for the `COOKIE_SIGNING_SALT`. All Firezone components in your cluster must use the same value.

If this is `null`, a shared value will automatically be generated on startup and used for all components on this machine. You do not need to set this except when you spread your cluster over multiple hosts.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settingsSecret.LIVE_VIEW_SIGNING_SALT`

A file containing a unique base64 encoded secret for the `LIVE_VIEW_SIGNING_SALT`. All Firezone components in your cluster must use the same value.

If this is `null`, a shared value will automatically be generated on startup and used for all components on this machine. You do not need to set this except when you spread your cluster over multiple hosts.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settingsSecret.RELEASE_COOKIE`

A file containing a unique secret identifier for the Erlang cluster. All Firezone components in your cluster must use the same value.

If this is `null`, a shared value will automatically be generated on startup and used for all components on this machine. You do not need to set this except when you spread your cluster over multiple hosts.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settingsSecret.SECRET_KEY_BASE`

A file containing a unique base64 encoded secret for the `SECRET_KEY_BASE`. All Firezone components in your cluster must use the same value.

If this is `null`, a shared value will automatically be generated on startup and used for all components on this machine. You do not need to set this except when you spread your cluster over multiple hosts.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settingsSecret.TOKENS_KEY_BASE`

A file containing a unique base64 encoded secret for the `TOKENS_KEY_BASE`. All Firezone components in your cluster must use the same value.

If this is `null`, a shared value will automatically be generated on startup and used for all components on this machine. You do not need to set this except when you spread your cluster over multiple hosts.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.settingsSecret.TOKENS_SALT`

A file containing a unique base64 encoded secret for the `TOKENS_SALT`. All Firezone components in your cluster must use the same value.

If this is `null`, a shared value will automatically be generated on startup and used for all components on this machine. You do not need to set this except when you spread your cluster over multiple hosts.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.smtp.configureManually`

Outbound email configuration is mandatory for Firezone and supports many different delivery adapters. Yet, most users will only need an SMTP relay to send emails, so this configuration enforced by default.

If you want to utilize an alternative way to send emails (e.g. via a supportd API-based service), enable this option and define `OUTBOUND_EMAIL_FROM`, `OUTBOUND_EMAIL_ADAPTER` and `OUTBOUND_EMAIL_ADAPTER_OPTS` manually via [`services.firezone.server.settings`](#servicesfirezoneserversettings) and/or [`services.firezone.server.settingsSecret`](#servicesfirezoneserversettingssecret).

The Firezone documentation holds [a list of supported Swoosh adapters](https://github.com/firezone/firezone/blob/main/website/src/app/docs/reference/env-vars/readme.mdx#outbound-emails).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.smtp.from`

Outbound SMTP FROM address

**Type:** `string`

**Example:**

```nix
"firezone@example.com"
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.smtp.host`

Outbound SMTP host

**Type:** `string`

**Example:**

```nix
"mail.example.com"
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.smtp.implicitTls`

Whether to use implicit TLS instead of STARTTLS (usually port 465)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.smtp.passwordFile`

File containing the password for the given username. Beware that a file in the nix store will be world readable.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/smtp-password"
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.smtp.port`

Outbound SMTP port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
465
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.smtp.username`

Username to authenticate against the SMTP relay

**Type:** `string`

**Example:**

```nix
"firezone@example.com"
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.web.enable`

Whether to enable the Firezone web server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.web.package`

The firezone-server-web package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firezone-server-web
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.web.address`

The address to listen on

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.web.externalUrl`

The external URL under which you will serve the web interface. You need to setup a reverse proxy for TLS termination, either with [`services.firezone.server.nginx.enable`](#servicesfirezoneservernginxenable) or manually.

**Type:** `string matching the pattern ^https://.+/$`

**Example:**

```nix
"https://firezone.example.com/"
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.web.port`

The port under which the web interface will be served locally

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.web.settings`

Environment variables for this component of the Firezone server. For a list of available variables, please refer to the [upstream definitions](https://github.com/firezone/firezone/blob/main/elixir/apps/domain/lib/domain/config/definitions.ex). Some variables like `OUTBOUND_EMAIL_ADAPTER_OPTS` require json values for which you can use `VAR = builtins.toJSON { /* ... */ }`.

This component will automatically inherit all variables defined via [`services.firezone.server.settings`](#servicesfirezoneserversettings) and [`services.firezone.server.settingsSecret`](#servicesfirezoneserversettingssecret), but which can be overwritten by this option.

**Type:** `open submodule of attribute set of (boolean or floating point number or signed integer or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)

## `services.firezone.server.web.trustedProxies`

A list of trusted proxies

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firezone/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firezone/server.nix)
