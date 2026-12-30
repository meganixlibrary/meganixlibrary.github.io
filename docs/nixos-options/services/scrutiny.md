---
title: "services.scrutiny"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.scrutiny"
license: "MIT"
options: 23
---

# services.scrutiny

## `services.scrutiny.enable`

Whether to enable Scrutiny, a web application for drive monitoring.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.package`

The scrutiny package to use.

**Type:** `package`

**Default:**

```nix
pkgs.scrutiny
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.collector.enable`

Whether to enable the Scrutiny metrics collector.

**Type:** `boolean`

**Default:**

```nix
config.services.scrutiny.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.collector.package`

The scrutiny-collector package to use.

**Type:** `package`

**Default:**

```nix
pkgs.scrutiny-collector
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.collector.schedule`

How often to run the collector in systemd calendar format.

**Type:** `string`

**Default:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.collector.settings`

Collector settings to be rendered into the collector configuration file.

See <https://github.com/AnalogJ/scrutiny/blob/master/example.collector.yaml>.

Options containing secret data should be set to an attribute set containing the attribute `_secret`. This attribute should be a string or structured JSON with `quote = false;`, pointing to a file that contains the value the option should be set to.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.collector.settings.api.endpoint`

Scrutiny app API endpoint for sending metrics to.

**Type:** `string`

**Default:**

```nix
"http://${config.services.scrutiny.settings.web.listen.host}:${config.services.scrutiny.settings.web.listen.port}${config.services.scrutiny.settings.web.listen.basepath}"
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.collector.settings.host.id`

Host ID for identifying/labelling groups of disks

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.collector.settings.log.level`

Log level for Scrutiny collector.

**Type:** `one of "INFO", "DEBUG"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.influxdb.enable`

Enables InfluxDB on the host system using the `services.influxdb2` NixOS module with default options.

If you already have InfluxDB configured, or wish to connect to an external InfluxDB instance, disable this option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.openFirewall`

Whether to enable opening the default ports in the firewall for Scrutiny.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings`

Scrutiny settings to be rendered into the configuration file.

See <https://github.com/AnalogJ/scrutiny/blob/master/example.scrutiny.yaml>.

Options containing secret data should be set to an attribute set containing the attribute `_secret`. This attribute should be a string or structured JSON with `quote = false;`, pointing to a file that contains the value the option should be set to.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.log.level`

Log level for Scrutiny.

**Type:** `one of "INFO", "DEBUG"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.influxdb.bucket`

InfluxDB bucket in which to store data.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.influxdb.host`

IP or hostname of the InfluxDB instance.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.influxdb.org`

InfluxDB organisation under which to store data.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.influxdb.port`

The port of the InfluxDB instance.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8086
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.influxdb.scheme`

URL scheme to use when connecting to InfluxDB.

**Type:** `string`

**Default:**

```nix
"http"
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.influxdb.tls.insecure_skip_verify`

Whether to enable skipping TLS verification when connecting to InfluxDB.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.influxdb.token`

Authentication token for connecting to InfluxDB.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.listen.basepath`

If Scrutiny will be behind a path prefixed reverse proxy, you can override this value to serve Scrutiny on a subpath.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/scrutiny"
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.listen.host`

Interface address for web application to bind to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)

## `services.scrutiny.settings.web.listen.port`

Port for web application to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/monitoring/scrutiny.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scrutiny.nix)
