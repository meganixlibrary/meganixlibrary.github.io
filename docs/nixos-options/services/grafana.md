---
title: "services.grafana"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.grafana"
license: "MIT"
options: 71
---

# services.grafana

**Parts of this page:**

- [services.grafana.settings](grafana/settings.md): 92 options

## `services.grafana.enable`

Whether to enable grafana.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.package`

The grafana package to use.

**Type:** `package`

**Default:**

```nix
pkgs.grafana
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.dataDir`

Data directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/grafana"
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.declarativePlugins`

If non-null, then a list of packages containing Grafana plugins to install. If set, plugins cannot be manually installed.

Keep in mind that this overrides any app that Grafana might preinstall. This affects for instance Grafana Drilldown (`grafana-metricsdrilldown-app`, `grafana-lokiexplore-app`, `grafana-exploretraces-app` and `grafana-pyroscope-app`), but also data-sources like `prometheus`, `loki`, `tempo` and `jaeger`.

**Type:** `null or (list of absolute path)`

**Default:**

```nix
null
```

**Example:**

```nix
with pkgs.grafanaPlugins; [ grafana-piechart-panel prometheus loki tempo ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.openFirewall`

Open the ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.enable`

Whether to enable provision.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.contactPoints.path`

Path to YAML contact points configuration. Can't be used with [`services.grafana.provision.alerting.contactPoints.settings`](#servicesgrafanaprovisionalertingcontactpointssettings) simultaneously. Can be either a directory or a single YAML file. Will end up in the store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.contactPoints.settings`

Grafana contact points configuration in Nix. Can't be used with [`services.grafana.provision.alerting.contactPoints.path`](#servicesgrafanaprovisionalertingcontactpointspath) simultaneously. See <https://grafana.com/docs/grafana/latest/administration/provisioning/#contact-points> for supported options.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  apiVersion = 1;

  contactPoints = [{
    orgId = 1;
    name = "cp_1";
    receivers = [{
      uid = "first_uid";
      type = "prometheus-alertmanager";
      settings.url = "http://test:9000";
    }];
  }];

  deleteContactPoints = [{
    orgId = 1;
    uid = "first_uid";
  }];
}
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.contactPoints.settings.apiVersion`

Config file version.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.contactPoints.settings.contactPoints`

List of contact points to import or update.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.contactPoints.settings.contactPoints.*.name`

Name of the contact point. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.contactPoints.settings.deleteContactPoints`

List of receivers that should be deleted.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.contactPoints.settings.deleteContactPoints.*.orgId`

Organization ID, default = 1.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.contactPoints.settings.deleteContactPoints.*.uid`

Unique identifier for the receiver. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.muteTimings.path`

Path to YAML mute timings configuration. Can't be used with [`services.grafana.provision.alerting.muteTimings.settings`](#servicesgrafanaprovisionalertingmutetimingssettings) simultaneously. Can be either a directory or a single YAML file. Will end up in the store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.muteTimings.settings`

Grafana mute timings configuration in Nix. Can't be used with [`services.grafana.provision.alerting.muteTimings.path`](#servicesgrafanaprovisionalertingmutetimingspath) simultaneously. See <https://grafana.com/docs/grafana/latest/administration/provisioning/#mute-timings> for supported options.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  apiVersion = 1;

  muteTimes = [{
    orgId = 1;
    name = "mti_1";
    time_intervals = [{
      times = [{
        start_time = "06:00";
        end_time = "23:59";
      }];
      weekdays = [
        "monday:wednesday"
        "saturday"
        "sunday"
      ];
      months = [
        "1:3"
        "may:august"
        "december"
      ];
      years = [
        "2020:2022"
        "2030"
      ];
      days_of_month = [
        "1:5"
        "-3:-1"
      ];
    }];
  }];

  deleteMuteTimes = [{
    orgId = 1;
    name = "mti_1";
  }];
}
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.muteTimings.settings.apiVersion`

Config file version.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.muteTimings.settings.deleteMuteTimes`

List of mute time intervals that should be deleted.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.muteTimings.settings.deleteMuteTimes.*.name`

Name of the mute time interval, must be unique. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.muteTimings.settings.deleteMuteTimes.*.orgId`

Organization ID, default = 1.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.muteTimings.settings.muteTimes`

List of mute time intervals to import or update.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.muteTimings.settings.muteTimes.*.name`

Name of the mute time interval, must be unique. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.policies.path`

Path to YAML notification policies configuration. Can't be used with [`services.grafana.provision.alerting.policies.settings`](#servicesgrafanaprovisionalertingpoliciessettings) simultaneously. Can be either a directory or a single YAML file. Will end up in the store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.policies.settings`

Grafana notification policies configuration in Nix. Can't be used with [`services.grafana.provision.alerting.policies.path`](#servicesgrafanaprovisionalertingpoliciespath) simultaneously. See <https://grafana.com/docs/grafana/latest/administration/provisioning/#notification-policies> for supported options.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  apiVersion = 1;

  policies = [{
    orgId = 1;
    receiver = "grafana-default-email";
    group_by = [ "..." ];
    matchers = [
      "alertname = Watchdog"
      "severity =~ \"warning|critical\""
    ];
    mute_time_intervals = [
      "abc"
    ];
    group_wait = "30s";
    group_interval = "5m";
    repeat_interval = "4h";
  }];

  resetPolicies = [
    1
  ];
}
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.policies.settings.apiVersion`

Config file version.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.policies.settings.policies`

List of contact points to import or update.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.policies.settings.resetPolicies`

List of orgIds that should be reset to the default policy.

**Type:** `list of signed integer`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.path`

Path to YAML rules configuration. Can't be used with [`services.grafana.provision.alerting.rules.settings`](#servicesgrafanaprovisionalertingrulessettings) simultaneously. Can be either a directory or a single YAML file. Will end up in the store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings`

Grafana rules configuration in Nix. Can't be used with [`services.grafana.provision.alerting.rules.path`](#servicesgrafanaprovisionalertingrulespath) simultaneously. See <https://grafana.com/docs/grafana/latest/administration/provisioning/#rules> for supported options.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  apiVersion = 1;

  groups = [{
    orgId = 1;
    name = "my_rule_group";
    folder = "my_first_folder";
    interval = "60s";
    rules = [{
      uid = "my_id_1";
      title = "my_first_rule";
      condition = "A";
      data = [{
        refId = "A";
        datasourceUid = "-100";
        model = {
          conditions = [{
            evaluator = {
              params = [ 3 ];
              type = "git";
            };
            operator.type = "and";
            query.params = [ "A" ];
            reducer.type = "last";
            type = "query";
          }];
          datasource = {
            type = "__expr__";
            uid = "-100";
          };
          expression = "1==0";
          intervalMs = 1000;
          maxDataPoints = 43200;
          refId = "A";
          type = "math";
        };
      }];
      dashboardUid = "my_dashboard";
      panelId = 123;
      noDataState = "Alerting";
      for = "60s";
      annotations.some_key = "some_value";
      labels.team = "sre_team1";
    }];
  }];

  deleteRules = [{
    orgId = 1;
    uid = "my_id_1";
  }];
}
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings.apiVersion`

Config file version.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings.deleteRules`

List of alert rule UIDs that should be deleted.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings.deleteRules.*.orgId`

Organization ID, default = 1

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings.deleteRules.*.uid`

Unique identifier for the rule. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings.groups`

List of rule groups to import or update.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings.groups.*.folder`

Name of the folder the rule group will be stored in. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings.groups.*.interval`

Interval that the rule group should be evaluated at. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.rules.settings.groups.*.name`

Name of the rule group. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.path`

Path to YAML templates configuration. Can't be used with [`services.grafana.provision.alerting.templates.settings`](#servicesgrafanaprovisionalertingtemplatessettings) simultaneously. Can be either a directory or a single YAML file. Will end up in the store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.settings`

Grafana templates configuration in Nix. Can't be used with [`services.grafana.provision.alerting.templates.path`](#servicesgrafanaprovisionalertingtemplatespath) simultaneously. See <https://grafana.com/docs/grafana/latest/administration/provisioning/#templates> for supported options.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  apiVersion = 1;

  templates = [{
    orgId = 1;
    name = "my_first_template";
    template = "Alerting with a custom text template";
  }];

  deleteTemplates = [{
    orgId = 1;
    name = "my_first_template";
  }];
}
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.settings.apiVersion`

Config file version.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.settings.deleteTemplates`

List of alert rule UIDs that should be deleted.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.settings.deleteTemplates.*.name`

Name of the template, must be unique. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.settings.deleteTemplates.*.orgId`

Organization ID, default = 1.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.settings.templates`

List of templates to import or update.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.settings.templates.*.name`

Name of the template, must be unique. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.alerting.templates.settings.templates.*.template`

Alerting with a custom text template

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.dashboards`

Declaratively provision Grafana's dashboards.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.dashboards.path`

Path to YAML dashboard configuration. Can't be used with [`services.grafana.provision.dashboards.settings`](#servicesgrafanaprovisiondashboardssettings) simultaneously. Can be either a directory or a single YAML file. Will end up in the store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.dashboards.settings`

Grafana dashboard configuration in Nix. Can't be used with [`services.grafana.provision.dashboards.path`](#servicesgrafanaprovisiondashboardspath) simultaneously. See <https://grafana.com/docs/grafana/latest/administration/provisioning/#dashboards> for supported options.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  apiVersion = 1;

  providers = [{
      name = "default";
      options.path = "/var/lib/grafana/dashboards";
  }];
}
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.dashboards.settings.apiVersion`

Config file version.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.dashboards.settings.providers`

List of dashboards to insert/update.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.dashboards.settings.providers.*.name`

A unique provider name.

**Type:** `string`

**Default:**

```nix
"default"
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.dashboards.settings.providers.*.options.path`

Path grafana will watch for dashboards. Required when using the 'file' type.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.dashboards.settings.providers.*.type`

Dashboard provider type.

**Type:** `string`

**Default:**

```nix
"file"
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources`

Declaratively provision Grafana's datasources.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.path`

Path to YAML datasource configuration. Can't be used with [`services.grafana.provision.datasources.settings`](#servicesgrafanaprovisiondatasourcessettings) simultaneously. Can be either a directory or a single YAML file. Will end up in the store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings`

Grafana datasource configuration in Nix. Can't be used with [`services.grafana.provision.datasources.path`](#servicesgrafanaprovisiondatasourcespath) simultaneously. See <https://grafana.com/docs/grafana/latest/administration/provisioning/#data-sources> for supported options.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  apiVersion = 1;

  datasources = [{
    name = "Graphite";
    type = "graphite";
  }];

  deleteDatasources = [{
    name = "Graphite";
    orgId = 1;
  }];
}
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.apiVersion`

Config file version.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources`

List of datasources to insert/update.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources.*.access`

Access mode. proxy or direct (Server or Browser in the UI). Required.

**Type:** `one of "proxy", "direct"`

**Default:**

```nix
"proxy"
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources.*.editable`

Allow users to edit datasources from the UI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources.*.jsonData`

Extra data for datasource plugins.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources.*.name`

Name of the datasource. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources.*.secureJsonData`

Datasource specific secure configuration. Please note that the contents of this option will end up in a world-readable Nix store. Use the file provider pointing at a reasonably secured file in the local filesystem to work around that. Look at the documentation for details: <https://grafana.com/docs/grafana/latest/setup-grafana/configure-grafana/#file-provider>

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources.*.type`

Datasource type. Required.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources.*.uid`

Custom UID which can be used to reference this datasource in other parts of the configuration, if not specified will be generated automatically.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.datasources.*.url`

Url of the datasource.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.deleteDatasources`

List of datasources that should be deleted from the database.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.deleteDatasources.*.name`

Name of the datasource to delete.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.deleteDatasources.*.orgId`

Organization ID of the datasource to delete.

**Type:** `signed integer`

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)

## `services.grafana.provision.datasources.settings.prune`

When `true`, provisioned datasources from this file will be deleted automatically when removed from [`services.grafana.provision.datasources.settings.datasources`](#servicesgrafanaprovisiondatasourcessettingsdatasources).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/grafana.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana.nix)
