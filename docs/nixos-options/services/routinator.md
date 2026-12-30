---
title: "services.routinator"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.routinator"
license: "MIT"
options: 14
---

# services.routinator

## `services.routinator.enable`

Whether to enable Routinator 3000.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.package`

The routinator package to use.

**Type:** `package`

**Default:**

```nix
pkgs.routinator
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.extraArgs`

Extra arguments passed to routinator, see <https://routinator.docs.nlnetlabs.nl/en/stable/manual-page.html#options> for options.";

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-rir-tals"
]
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.extraServerArgs`

Extra arguments passed to the server subcommand, see <https://routinator.docs.nlnetlabs.nl/en/stable/manual-page.html#subcmd-server> for options.";

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--rtr-client-metrics"
]
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings`

Configuration for Routinator 3000, see <https://routinator.docs.nlnetlabs.nl/en/stable/manual-page.html#configuration-file> for options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.expire`

An integer value specifying the number of seconds an RTR client is requested to use a data set if it cannot get an update before throwing it away and continuing with no data at all.

**Type:** `null or signed integer`

**Default:**

```nix
7200
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.http-listen`

An array of string values each providing an address and port on which the HTTP server should listen. Address and port should be separated by a colon. IPv6 address should be enclosed in square brackets.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.log`

A string specifying where to send log messages to. See, <https://routinator.docs.nlnetlabs.nl/en/stable/manual-page.html#term-log>

**Type:** `null or one of "default", "stderr", "syslog", "file"`

**Default:**

```nix
"default"
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.log-file`

A string value containing the path to a file to which log messages will be appended if the log configuration value is set to file. In this case, the value is mandatory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.log-level`

A string value specifying the maximum log level for which log messages should be emitted. See, <https://routinator.docs.nlnetlabs.nl/en/stable/manual-page.html#logging>

**Type:** `null or one of "error", "warn", "info", "debug"`

**Default:**

```nix
"warn"
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.refresh`

An integer value specifying the number of seconds Routinator should wait between consecutive validation runs in server mode. The next validation run will happen earlier, if objects expire earlier.

**Type:** `null or signed integer`

**Default:**

```nix
600
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.repository-dir`

The path where the collected RPKI data is stored.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/routinator/rpki-cache"
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.retry`

An integer value specifying the number of seconds an RTR client is requested to wait after it failed to receive a data set.

**Type:** `null or signed integer`

**Default:**

```nix
600
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)

## `services.routinator.settings.rtr-listen`

An array of string values each providing an address and port on which the RTR server should listen in TCP mode. Address and port should be separated by a colon. IPv6 address should be enclosed in square brackets.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/routinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/routinator.nix)
