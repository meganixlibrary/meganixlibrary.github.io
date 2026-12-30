---
title: "services.anubis"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.anubis"
license: "MIT"
options: 38
---

# services.anubis

## `services.anubis.package`

The anubis package to use.

**Type:** `package`

**Default:**

```nix
pkgs.anubis
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions`

Default options for all instances of Anubis.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.enable`

Whether to enable this instance of Anubis.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.extraFlags`

A list of extra flags to be passed to Anubis.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-metrics-bind \"\""
]
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.group`

The group under which Anubis is run.

This module utilizes systemd's DynamicUser feature. See the corresponding section in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) for more details.

**Type:** `string`

**Default:**

```nix
"anubis"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.policy`

Anubis policy configuration.

See [the documentation](https://anubis.techaro.lol/docs/admin/policies) for details.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.policy.extraBots`

Additional bot rules appended to the policy.

When `useDefaultBotRules` is `true`, these rules are added after Anubis's default rules. When `false`, only these rules are used.

**Type:** `list of (JSON value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "my-bot";
    user_agent_regex = "MyBot/.*";
    action = "ALLOW";
  }
]
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.policy.settings`

Additional policy settings merged into the policy file.

Common settings include `dnsbl`, `store`, `logging`, `thresholds`, `impressum`, `openGraph`, and `statusCodes`.

See [the documentation](https://anubis.techaro.lol/docs/admin/policies) for available options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dnsbl = false;
  store = {
    backend = "bbolt";
    parameters.path = "/var/lib/anubis/data.bdb";
  };
}
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.policy.useDefaultBotRules`

Whether to include Anubis's default bot detection rules via the `(data)/meta/default-config.yaml` import.

Set to `false` to define your own bot rules from scratch using `extraBots`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.settings`

Freeform configuration via environment variables for Anubis.

See [the documentation](https://anubis.techaro.lol/docs/admin/installation) for a complete list of available environment variables.

**Type:** `open submodule of attribute set of (null or string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.settings.BIND_NETWORK`

The network family that Anubis should bind to.

Accepts anything supported by Go's [`net.Listen`](https://pkg.go.dev/net#Listen).

Common values are `tcp` and `unix`.

**Type:** `string`

**Default:**

```nix
"unix"
```

**Example:**

```nix
"tcp"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.settings.DIFFICULTY`

The difficulty required for clients to solve the challenge.

Currently, this means the amount of leading zeros in a successful response.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.settings.METRICS_BIND_NETWORK`

The network family that the metrics server should bind to.

Accepts anything supported by Go's [`net.Listen`](https://pkg.go.dev/net#Listen).

Common values are `tcp` and `unix`.

**Type:** `string`

**Default:**

```nix
"unix"
```

**Example:**

```nix
"tcp"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.settings.OG_PASSTHROUGH`

Whether to enable Open Graph tag passthrough.

This enables social previews of resources protected by Anubis without having to exempt each scraper individually.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.settings.POLICY_FNAME`

The policy file to use. Leave this as `null` to use the policy generated from [`services.anubis.instances.<name>.policy`](#servicesanubisinstancesnamepolicy).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.settings.SERVE_ROBOTS_TXT`

Whether to serve a default robots.txt that denies access to common AI bots by name and all other bots by wildcard.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.settings.WEBMASTER_EMAIL`

If set, shows a contact email address when rendering error pages.

This email address will be how users can get in contact with administrators.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"alice@example.com"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.defaultOptions.user`

The user under which Anubis is run.

This module utilizes systemd's DynamicUser feature. See the corresponding section in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) for more details.

**Type:** `string`

**Default:**

```nix
"anubis"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances`

An attribute set of Anubis instances.

The attribute name may be an empty string, in which case the `-<name>` suffix is not added to the service name and socket paths.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.enable`

Whether to enable this instance of Anubis.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.extraFlags`

A list of extra flags to be passed to Anubis.

**Type:** `list of string`

**Default:**

```nix
config.services.anubis.defaultOptions.extraFlags
```

**Example:**

```nix
[
  "-metrics-bind \"\""
]
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.group`

The group under which Anubis is run.

This module utilizes systemd's DynamicUser feature. See the corresponding section in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) for more details.

**Type:** `string`

**Default:**

```nix
config.services.anubis.defaultOptions.group
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.policy`

Anubis policy configuration.

See [the documentation](https://anubis.techaro.lol/docs/admin/policies) for details.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.policy.extraBots`

Additional bot rules appended to the policy.

When `useDefaultBotRules` is `true`, these rules are added after Anubis's default rules. When `false`, only these rules are used.

**Type:** `list of (JSON value)`

**Default:**

```nix
config.services.anubis.defaultOptions.policy.extraBots
```

**Example:**

```nix
[
  {
    name = "my-bot";
    user_agent_regex = "MyBot/.*";
    action = "ALLOW";
  }
]
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.policy.settings`

Additional policy settings merged into the policy file.

Common settings include `dnsbl`, `store`, `logging`, `thresholds`, `impressum`, `openGraph`, and `statusCodes`.

See [the documentation](https://anubis.techaro.lol/docs/admin/policies) for available options.

**Type:** `JSON value`

**Default:**

```nix
config.services.anubis.defaultOptions.policy.settings
```

**Example:**

```nix
{
  dnsbl = false;
  store = {
    backend = "bbolt";
    parameters.path = "/var/lib/anubis/data.bdb";
  };
}
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.policy.useDefaultBotRules`

Whether to include Anubis's default bot detection rules via the `(data)/meta/default-config.yaml` import.

Set to `false` to define your own bot rules from scratch using `extraBots`.

**Type:** `boolean`

**Default:**

```nix
config.services.anubis.defaultOptions.policy.useDefaultBotRules
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings`

Freeform configuration via environment variables for Anubis.

See [the documentation](https://anubis.techaro.lol/docs/admin/installation) for a complete list of available environment variables.

**Type:** `open submodule of attribute set of (null or string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.BIND`

The address that Anubis listens to. See Go's [`net.Listen`](https://pkg.go.dev/net#Listen) for syntax. When using unix sockets:

- use the prefix "/run/anubis/anubis/" if the instance name is the empty string,
- "/run/anubis/anubis-\<name>/" otherwise.

Defaults to Unix domain sockets. To use TCP sockets, set this to a TCP address and `BIND_NETWORK` to `"tcp"`.

**Type:** `string`

**Default:**

```nix
"/run/anubis/anubis-‹name›/anubis.sock"
```

**Example:**

```nix
":8080"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.BIND_NETWORK`

The network family that Anubis should bind to.

Accepts anything supported by Go's [`net.Listen`](https://pkg.go.dev/net#Listen).

Common values are `tcp` and `unix`.

**Type:** `string`

**Default:**

```nix
config.services.anubis.defaultOptions.settings.BIND_NETWORK
```

**Example:**

```nix
"tcp"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.DIFFICULTY`

The difficulty required for clients to solve the challenge.

Currently, this means the amount of leading zeros in a successful response.

**Type:** `signed integer`

**Default:**

```nix
config.services.anubis.defaultOptions.settings.DIFFICULTY
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.METRICS_BIND`

The address Anubis' metrics server listens to. See Go's [`net.Listen`](https://pkg.go.dev/net#Listen) for syntax. When using unix sockets:

- use the prefix "/run/anubis/anubis/" if the instance name is the empty string,
- "/run/anubis/anubis-\<name>/" otherwise.

The metrics server is enabled by default and may be disabled. However, due to implementation details, this is only possible by setting a command line flag. See [`services.anubis.defaultOptions.extraFlags`](#servicesanubisdefaultoptionsextraflags) for an example.

Defaults to Unix domain sockets. To use TCP sockets, set this to a TCP address and `METRICS_BIND_NETWORK` to `"tcp"`.

**Type:** `string`

**Default:**

```nix
"/run/anubis/anubis-‹name›/anubis-metrics.sock"
```

**Example:**

```nix
"127.0.0.1:8081"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.METRICS_BIND_NETWORK`

The network family that the metrics server should bind to.

Accepts anything supported by Go's [`net.Listen`](https://pkg.go.dev/net#Listen).

Common values are `tcp` and `unix`.

**Type:** `string`

**Default:**

```nix
config.services.anubis.defaultOptions.settings.METRICS_BIND_NETWORK
```

**Example:**

```nix
"tcp"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.OG_PASSTHROUGH`

Whether to enable Open Graph tag passthrough.

This enables social previews of resources protected by Anubis without having to exempt each scraper individually.

**Type:** `boolean`

**Default:**

```nix
config.services.anubis.defaultOptions.settings.OG_PASSTHROUGH
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.POLICY_FNAME`

The policy file to use. Leave this as `null` to use the policy generated from [`services.anubis.instances.<name>.policy`](#servicesanubisinstancesnamepolicy).

**Type:** `null or absolute path`

**Default:**

```nix
config.services.anubis.defaultOptions.settings.POLICY_FNAME
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.SERVE_ROBOTS_TXT`

Whether to serve a default robots.txt that denies access to common AI bots by name and all other bots by wildcard.

**Type:** `boolean`

**Default:**

```nix
config.services.anubis.defaultOptions.settings.SERVE_ROBOTS_TXT
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.TARGET`

The reverse proxy target that Anubis is protecting. This is a required option.

The usage of Unix domain sockets is supported by the following syntax: `unix:///path/to/socket.sock`.

**Type:** `string`

**Example:**

```nix
"http://127.0.0.1:8000"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.settings.WEBMASTER_EMAIL`

If set, shows a contact email address when rendering error pages.

This email address will be how users can get in contact with administrators.

**Type:** `null or string`

**Default:**

```nix
config.services.anubis.defaultOptions.settings.WEBMASTER_EMAIL
```

**Example:**

```nix
"alice@example.com"
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)

## `services.anubis.instances.<name>.user`

The user under which Anubis is run.

This module utilizes systemd's DynamicUser feature. See the corresponding section in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) for more details.

**Type:** `string`

**Default:**

```nix
config.services.anubis.defaultOptions.user
```

**Declared in:** [nixos/modules/services/networking/anubis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/anubis.nix)
