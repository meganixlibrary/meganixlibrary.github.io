---
title: "services.prometheus"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus"
license: "MIT"
options: 116
---

# services.prometheus

**Parts of this page:**

- [services.prometheus.exporters](prometheus/exporters.md): 1,372 options on 104 pages
- [services.prometheus.remoteWrite](prometheus/remoteWrite.md): 43 options
- [services.prometheus.scrapeConfigs](prometheus/scrapeConfigs.md): 535 options on 30 pages

## `services.prometheus.enable`

Whether to enable Prometheus monitoring daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.enableAgentMode`

Whether to enable agent mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.enableReload`

Reload prometheus when configuration file changes (instead of restart).

The following property holds: switching to a configuration (`switch-to-configuration`) that changes the prometheus configuration only finishes successfully when prometheus has finished loading the new configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.package`

The prometheus package to use.

**Type:** `package`

**Default:**

```nix
pkgs.prometheus
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.alertmanager.enable`

Whether to enable Prometheus Alertmanager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.package`

The prometheus-alertmanager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.prometheus-alertmanager
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.checkConfig`

Check configuration with `amtool check-config`. The call to `amtool` is subject to sandboxing by Nix.

If you use credentials stored in external files (`environmentFile`, etc), they will not be visible to `amtool` and it will report errors, despite a correct configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.clusterPeers`

Initial peers for HA cluster.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.configText`

Alertmanager configuration as YAML text. If non-null, this option defines the text that is written to alertmanager.yml. If null, the contents of alertmanager.yml is generated from the structured config options.

The contents of the resulting config file are processed using envsubst. `$` needs to be escaped as `$$` to be preserved.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.configuration`

Alertmanager configuration as nix attribute set.

The contents of the resulting config file are processed using envsubst. `$` needs to be escaped as `$$` to be preserved.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.environmentFile`

File to load as environment file. Environment variables from this file will be interpolated into the config file using envsubst with this syntax: `$ENVIRONMENT ${VARIABLE}`

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/root/alertmanager.env"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.extraFlags`

Extra commandline options when launching the Alertmanager.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.listenAddress`

Address to listen on for the web interface and API. Empty string will listen on all interfaces. "localhost" will listen on 127.0.0.1 (but not ::1).

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.logFormat`

If set use a syslog logger or JSON logging.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.logLevel`

Only log messages with the given severity or above.

**Type:** `one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
"warn"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.openFirewall`

Open port in firewall for incoming connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.port`

Port to listen on for the web interface and API.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9093
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager.webExternalUrl`

The URL under which Alertmanager is externally reachable (for example, if Alertmanager is served via a reverse proxy). Used for generating relative and absolute links back to Alertmanager itself. If the URL has a path portion, it will be used to prefix all HTTP endoints served by Alertmanager. If omitted, relevant URL components will be derived automatically.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager.nix)

## `services.prometheus.alertmanager-ntfy.enable`

Whether to enable alertmanager-ntfy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.package`

The alertmanager-ntfy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.alertmanager-ntfy
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.extraConfigFiles`

Config files to merge into the settings defined in [`services.prometheus.alertmanager-ntfy.settings`](#servicesprometheusalertmanager-ntfysettings). This is useful to avoid putting secrets into the Nix store. See <https://github.com/alexbakker/alertmanager-ntfy> for more information.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/alertmanager-ntfy.yml"
]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings`

Configuration of alertmanager-ntfy. See <https://github.com/alexbakker/alertmanager-ntfy> for more information.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.http.addr`

The address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:8000"
```

**Example:**

```nix
":8000"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.ntfy.baseurl`

The base URL of the ntfy.sh instance.

**Type:** `string`

**Example:**

```nix
"https://ntfy.sh"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.ntfy.notification.priority`

The ntfy.sh message priority (see <https://docs.ntfy.sh/publish/#message-priority> for more information). Can either be a hardcoded string or a gval expression that evaluates to a string.

**Type:** `string`

**Default:**

```nix
"status == \"firing\" ? \"high\" : \"default\""
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.ntfy.notification.tags`

Tags to add to ntfy.sh messages. See <https://docs.ntfy.sh/publish/#tags-emojis> for more information.

**Type:** `list of (submodule)`

**Default:**

```nix
[
  {
    condition = "status == \"resolved\"";
    tag = "green_circle";
  }
  {
    condition = "status == \"firing\"";
    tag = "red_circle";
  }
]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.ntfy.notification.tags.*.condition`

The condition under which this tag should be added. Tags with no condition are always included.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"status == \"firing\""
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.ntfy.notification.tags.*.tag`

The tag to add. See <https://docs.ntfy.sh/emojis> for a list of all supported emojis.

**Type:** `string`

**Example:**

```nix
"rotating_light"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.ntfy.notification.templates.description`

The ntfy.sh message description template.

**Type:** `string`

**Default:**

```nix
''
  {{ index .Annotations "description" }}
''
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.ntfy.notification.templates.title`

The ntfy.sh message title template.

**Type:** `string`

**Default:**

```nix
''
  {{ if eq .Status "resolved" }}Resolved: {{ end }}{{ index .Annotations "summary" }}
''
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanager-ntfy.settings.ntfy.notification.topic`

**Note:** when using ntfy.sh and other public instances it is recommended to set this option to an empty string and set the actual topic via [`services.prometheus.alertmanager-ntfy.extraConfigFiles`](#servicesprometheusalertmanager-ntfyextraconfigfiles) since the `topic` in `ntfy.sh` is essentially a password.

The topic to which alerts should be published. Can either be a hardcoded string or a gval expression that evaluates to a string.

**Type:** `string`

**Example:**

```nix
"alertmanager"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-ntfy.nix)

## `services.prometheus.alertmanagerGotify.enable`

Whether to enable alertmagager-gotify.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.package`

The alertmanager-gotify-bridge package to use.

**Type:** `package`

**Default:**

```nix
pkgs.alertmanager-gotify-bridge
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.bindAddress`

The address the server will listen on (bind address).

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.debug`

Enables extended logs for debugging purposes. Should be disabled in productive mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.defaultPriority`

The default priority for messages sent to gotify.

**Type:** `signed integer`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.dispatchErrors`

When enabled, alerts will be tried to dispatch with an error message regarding faulty templating or missing fields to help debugging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.environmentFile`

File containing additional config environment variables for alertmanager-gotify-bridge. This is especially for secrets like GOTIFY_TOKEN and AUTH_PASSWORD.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.extendedDetails`

When enabled, alerts are presented in HTML format and include colorized status (FIR\|RES), alert start time, and a link to the generator of the alert.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.gotifyEndpoint.host`

The hostname or ip your gotify endpoint is running.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.gotifyEndpoint.port`

The port your gotify endpoint is running.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.gotifyEndpoint.tls`

If your gotify endpoint uses https, leave this option set to default

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.messageAnnotation`

Annotation holding the alert message.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.metrics.namespace`

The namescape of the metrics.

**Type:** `string`

**Default:**

```nix
"alertmanager-gotify-bridge"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.metrics.path`

The path under which the metrics will be exposed.

**Type:** `string`

**Default:**

```nix
"/metrics"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.metrics.username`

The username used to access your metrics.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.openFirewall`

Opens the bridge port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.port`

The local port the bridge is listening on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.priorityAnnotation`

Annotation holding the priority of the alert.

**Type:** `string`

**Default:**

```nix
"priority"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.timeout`

The time between sending a message and the timeout.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.titleAnnotation`

Annotation holding the title of the alert

**Type:** `string`

**Default:**

```nix
"summary"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerGotify.webhookPath`

The URL path to handle requests on.

**Type:** `string`

**Default:**

```nix
"/gotify_webhook"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-gotify-bridge.nix)

## `services.prometheus.alertmanagerIrcRelay.enable`

Whether to enable Alertmanager IRC Relay.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-irc-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-irc-relay.nix)

## `services.prometheus.alertmanagerIrcRelay.package`

The alertmanager-irc-relay package to use.

**Type:** `package`

**Default:**

```nix
pkgs.alertmanager-irc-relay
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-irc-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-irc-relay.nix)

## `services.prometheus.alertmanagerIrcRelay.extraFlags`

Extra command line options to pass to alertmanager-irc-relay.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-irc-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-irc-relay.nix)

## `services.prometheus.alertmanagerIrcRelay.settings`

Configuration for Alertmanager IRC Relay as a Nix attribute set. For a reference, check out the [example configuration](https://github.com/google/alertmanager-irc-relay#configuring-and-running-the-bot) and the [source code](https://github.com/google/alertmanager-irc-relay/blob/master/config.go).

Note: The webhook's URL MUST point to the IRC channel where the message should be posted. For `#mychannel` from the example, this would be `http://localhost:8080/mychannel`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  http_host = "localhost";
  http_port = 8000;

  irc_host = "irc.example.com";
  irc_port = 7000;
  irc_nickname = "myalertbot";

  irc_channels = [
    { name = "#mychannel"; }
  ];
}
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-irc-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-irc-relay.nix)

## `services.prometheus.alertmanagerNotificationQueueCapacity`

The capacity of the queue for pending alert manager notifications.

**Type:** `signed integer`

**Default:**

```nix
10000
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.alertmanagerWebhookLogger.enable`

Whether to enable Alertmanager Webhook Logger.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-webhook-logger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-webhook-logger.nix)

## `services.prometheus.alertmanagerWebhookLogger.package`

The alertmanager-webhook-logger package to use.

**Type:** `package`

**Default:**

```nix
pkgs.alertmanager-webhook-logger
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-webhook-logger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-webhook-logger.nix)

## `services.prometheus.alertmanagerWebhookLogger.extraFlags`

Extra command line options to pass to alertmanager-webhook-logger.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/alertmanager-webhook-logger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/alertmanager-webhook-logger.nix)

## `services.prometheus.alertmanagers`

A list of alertmanagers to send alerts to. See [the official documentation](https://prometheus.io/docs/prometheus/latest/configuration/configuration/#alertmanager_config) for more information.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ {
  scheme = "https";
  path_prefix = "/alertmanager";
  static_configs = [ {
    targets = [
      "prometheus.domain.tld"
    ];
  } ];
} ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.checkConfig`

Check configuration with `promtool check`. The call to `promtool` is subject to sandboxing by Nix.

If you use credentials stored in external files (`password_file`, `bearer_token_file`, etc), they will not be visible to `promtool` and it will report errors, despite a correct configuration. To resolve this, you may set this option to `"syntax-only"` in order to only syntax check the Prometheus configuration.

**Type:** `boolean or value "syntax-only" (singular enum)`

**Default:**

```nix
true
```

**Example:**

```nix
"syntax-only"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.configText`

If non-null, this option defines the text that is written to prometheus.yml. If null, the contents of prometheus.yml is generated from the structured config options.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.extraFlags`

Extra commandline options when launching Prometheus.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.globalConfig`

Parameters that are valid in all configuration contexts. They also serve as defaults for other configuration sections

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.globalConfig.evaluation_interval`

How frequently to evaluate rules by default.

Defaults to `1m` in prometheus when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.globalConfig.external_labels`

The labels to add to any time series or alerts when communicating with external systems (federation, remote storage, Alertmanager).

**Type:** `null or (attribute set of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.globalConfig.query_log_file`

Path to the file prometheus should write its query log to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.globalConfig.scrape_interval`

How frequently to scrape targets by default.

Defaults to `1m` in prometheus when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.globalConfig.scrape_timeout`

How long until a scrape request times out.

Defaults to `10s` in prometheus when set to `null`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.listenAddress`

Address to listen on for the web interface, API, and telemetry.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9090
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.pushgateway.enable`

Whether to enable Prometheus Pushgateway.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.package`

The prometheus-pushgateway package to use.

**Type:** `package`

**Default:**

```nix
pkgs.prometheus-pushgateway
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.extraFlags`

Extra commandline options when launching the Pushgateway.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.log.format`

Set the log target and format.

`null` will default to `logger:stderr`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"logger:syslog?appname=bob&local=7"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.log.level`

Only log messages with the given severity or above.

`null` will default to `info`.

**Type:** `null or one of "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.persistMetrics`

Whether to persist metrics to a file.

When enabled metrics will be saved to a file called `metrics` in the directory `/var/lib/pushgateway`. The directory below `/var/lib` can be set using [`services.prometheus.pushgateway.stateDir`](#servicesprometheuspushgatewaystatedir).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.persistence.interval`

The minimum interval at which to write out the persistence file.

`null` will default to `5m`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"10m"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.stateDir`

Directory below `/var/lib` to store metrics.

This directory will be created automatically using systemd's StateDirectory mechanism when [`services.prometheus.pushgateway.persistMetrics`](#servicesprometheuspushgatewaypersistmetrics) is enabled.

**Type:** `string`

**Default:**

```nix
"pushgateway"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.web.external-url`

The URL under which Pushgateway is externally reachable.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.web.listen-address`

Address to listen on for the web interface, API and telemetry.

`null` will default to `:9091`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.web.route-prefix`

Prefix for the internal routes of web endpoints.

Defaults to the path of [`services.prometheus.pushgateway.web.external-url`](#servicesprometheuspushgatewaywebexternal-url).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.pushgateway.web.telemetry-path`

Path under which to expose metrics.

`null` will default to `/metrics`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/pushgateway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/pushgateway.nix)

## `services.prometheus.remoteRead`

Parameters of the endpoints to query from. See [the official documentation](https://prometheus.io/docs/prometheus/latest/configuration/configuration/#remote_read) for more information.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.basic_auth`

Sets the `Authorization` header on every remote read request with the configured username and password. password and password_file are mutually exclusive.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.basic_auth.password`

HTTP password

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.basic_auth.password_file`

HTTP password file

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.basic_auth.username`

HTTP username

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.bearer_token`

Sets the `Authorization` header on every remote read request with the configured bearer token. It is mutually exclusive with `bearer_token_file`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.bearer_token_file`

Sets the `Authorization` header on every remote read request with the bearer token read from the configured file. It is mutually exclusive with `bearer_token`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.headers`

Custom HTTP headers to be sent along with each remote read request. Be aware that headers that are set by Prometheus itself can't be overwritten.

**Type:** `null or (attribute set of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.name`

Name of the remote read config, which if specified must be unique among remote read configs. The name will be used in metrics and logging in place of a generated value to help users distinguish between remote read configs.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.proxy_url`

Optional Proxy URL.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.read_recent`

Whether reads should be made for queries for time ranges that the local storage should have complete data for.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.remote_timeout`

Timeout for requests to the remote read endpoint.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.required_matchers`

An optional list of equality matchers which have to be present in a selector to query the remote read endpoint.

**Type:** `null or (attribute set of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.tls_config`

Configures the remote read request's TLS settings.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.tls_config.ca_file`

CA certificate to validate API server certificate with.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.tls_config.cert_file`

Certificate file for client cert authentication to the server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.tls_config.insecure_skip_verify`

Disable validation of the server certificate.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.tls_config.key_file`

Key file for client cert authentication to the server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.tls_config.server_name`

ServerName extension to indicate the name of the server. http://tools.ietf.org/html/rfc4366#section-3.1

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.remoteRead.*.url`

ServerName extension to indicate the name of the server. http://tools.ietf.org/html/rfc4366#section-3.1

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.retentionTime`

How long to retain samples in storage.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"15d"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.ruleFiles`

Any additional rules files to include in this configuration.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.rules`

Alerting and/or Recording rules to evaluate at runtime.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.sachet.enable`

Whether to enable Sachet, an SMS alerting tool for the Prometheus Alertmanager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/sachet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/sachet.nix)

## `services.prometheus.sachet.address`

The address Sachet will listen to.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/sachet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/sachet.nix)

## `services.prometheus.sachet.configuration`

Sachet's configuration as a nix attribute set.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  providers = {
    twilio = {
      # environment variables gets expanded at runtime
      account_sid = "$TWILIO_ACCOUNT";
      auth_token = "$TWILIO_TOKEN";
    };
  };
  templates = [ ./some-template.tmpl ];
  receivers = [{
    name = "pager";
    provider = "twilio";
    to = [ "+33123456789" ];
    text = "{{ template \"message\" . }}";
  }];
}
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/sachet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/sachet.nix)

## `services.prometheus.sachet.port`

The port Sachet will listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9876
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/sachet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/sachet.nix)

## `services.prometheus.stateDir`

Directory below `/var/lib` to store Prometheus metrics data. This directory will be created automatically using systemd's StateDirectory mechanism.

**Type:** `string`

**Default:**

```nix
"prometheus2"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.webConfigFile`

Specifies which file should be used as web.config.file and be passed on startup. See <https://prometheus.io/docs/prometheus/latest/configuration/https/> for valid options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.webExternalUrl`

The URL under which Prometheus is externally reachable (for example, if Prometheus is served via a reverse proxy).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://example.com/"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/default.nix)

## `services.prometheus.xmpp-alerts.enable`

Whether to enable XMPP Web hook service for Alertmanager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/xmpp-alerts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/xmpp-alerts.nix)

## `services.prometheus.xmpp-alerts.settings`

Configuration for prometheus xmpp-alerts, see <https://github.com/jelmer/prometheus-xmpp-alerts/blob/master/xmpp-alerts.yml.example> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/xmpp-alerts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/xmpp-alerts.nix)
