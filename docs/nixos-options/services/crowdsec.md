---
title: "services.crowdsec"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.crowdsec"
license: "MIT"
options: 55
---

# services.crowdsec

## `services.crowdsec.enable`

Whether to enable CrowdSec Security Engine.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.package`

The crowdsec package to use.

**Type:** `package`

**Default:**

```nix
pkgs.crowdsec
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.autoUpdateService`

Whether to enable if `true` `cscli hub update` will be executed daily. See `https://docs.crowdsec.net/docs/cscli/cscli_hub_update/` for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.extraGroups`

List of additional groups that are assigned to the crowdsec user.

The main usecase for this is to allow reading group readable log files.

**Type:** `list of string`

**Default:**

```nix
[ "systemd-journal" ]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.group`

The group to run crowdsec as

**Type:** `string`

**Default:**

```nix
"crowdsec"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.hub`

Hub collections, parsers, AppSec rules, etc.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.hub.appsec-configs`

List of hub appsec configurations to install

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "crowdsecurity/appsec-default"
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.hub.appsec-rules`

List of hub appsec rules to install

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "crowdsecurity/base-config"
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.hub.collections`

List of hub collections to install

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "crowdsecurity/linux"
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.hub.parsers`

List of hub parsers to install

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "crowdsecurity/sshd-logs"
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.hub.postoverflows`

List of hub postoverflows to install

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "crowdsecurity/auditd-nix-wrappers-whitelist-process"
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.hub.scenarios`

List of hub scenarios to install

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "crowdsecurity/ssh-bf"
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.name`

Name of the machine when registering it at the central or local api.

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.readOnlyPaths`

Additional read-only paths from the host which the crowdsec service can access.

The main usecase for this is to allow crowdsec to read additional log files.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/var/log/vaultwarden"
  "/var/log/nginx"
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings`

Set of various configuration attributes

**Type:** `submodule`

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.acquisitions`

A list of acquisition specifications, which define the data sources you want to be parsed.

See <https://docs.crowdsec.net/u/getting_started/post_installation/acquisition/> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[
  {
    journalctl_filter = [
      "_SYSTEMD_UNIT=sshd.service"
    ];
    labels = {
      type = "syslog";
    };
    source = "journalctl";
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.appsecConfigs`

A list of appsec configs specifications.

See <https://docs.crowdsec.net/docs/next/appsec/configuration/> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    default_remediation = "ban";
    name = "crowdsecurity/my-appsec-config";
    on_load = [
      {
        apply = [
          "SetMaxBodySize(20971520)"
          "SetBodySizeExceededAction(\"partial\")"
        ];
      }
    ];
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config`

Settings for the main CrowdSec configuration file.

Defaults are *mostly* equal to the default linux config file: <https://github.com/crowdsecurity/crowdsec/blob/master/config/config.yaml>.

See the upstream documentation for possible values: <https://docs.crowdsec.net/docs/configuration/crowdsec_configuration/#configuration-directives>.

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.api.client.credentials_path`

Path to the credential file that contains the API URL and login/password.

**Type:** `absolute path or non-empty string`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.data_dir}/local_api_credentials.yaml
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.api.server.enable`

Whether to enable the CrowdSec Local API.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.api.server.console_path`

The path to the console configuration.

**Type:** `absolute path`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.data_dir}/console.yaml
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.api.server.listen_uri`

The address and port on which the API will listen on in the form of `host:port`.

**Type:** `non-empty string`

**Default:**

```nix
"127.0.0.1:8080"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.api.server.online_client.credentials_path`

Path to a file containing credentials for the Central API. To automatically register with `crowdsec-setup`, set this option (typically to `/var/lib/crowdsec/online_api_credentials.yaml`). The file will be automatically created, unless it already exists.

**Type:** `null or absolute path or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"\${config.services.crowdsec.settings.config.config_paths.data_dir}/online_api_credentials.yaml"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.api.server.profiles_path`

Path to the profiles file.

**Type:** `absolute path`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.config_dir}/profiles.yaml
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.common.log_media`

Log media

**Type:** `one of "stdout", "file"`

**Default:**

```nix
"stdout"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.config_paths.config_dir`

Main configuration directory of crowdsec.

**Type:** `absolute path`

**Default:**

```nix
"/etc/crowdsec"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.config_paths.data_dir`

This is where crowdsec is going to store data, such as files downloaded by scenarios, geolocalisation database, metabase configuration database, or even SQLite database.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/crowdsec/data"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.config_paths.hub_dir`

Directory where `cscli` will store parsers, scenarios, collections and such.

**Type:** `absolute path`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.data_dir}/hub
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.config_paths.index_path`

Path to the `.index.json` file downloaded by `cscli` to know the list of available configurations.

**Type:** `absolute path`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.hub_dir}/.index.json
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.config_paths.notification_dir`

Path to directory where configuration files for notification plugins are kept.

**Type:** `absolute path`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.config_dir}/notifications
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.config_paths.pattern_dir`

Path to directory where pattern files are located.

**Type:** `absolute path`

**Default:**

```nix
''
  A directory which contains the patterns of `config.services.crowdsec.settings.patterns` and the patterns
  from this directory: <https://github.com/crowdsecurity/crowdsec/tree/master/config/patterns>.
''
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.config_paths.plugin_dir`

Path to directory where the plugin binaries/scripts are located.

**Type:** `absolute path`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.config_dir}/plugins
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.config_paths.simulation_path`

This file is generated from `config.services.crowdsec.settings.simulation`.

**Type:** `absolute path`

**Default:**

```nix
${config_paths.config_dir}/simulation.yaml
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.crowdsec_service.acquisition_dir`

Path to a directory where each yaml is considered as a acquisition configuration file containing logs that needs to be read. If both acquisition_dir and acquisition_path are specified, the entries are merged altogether.

**Type:** `absolute path`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.config_dir}/acquis.d
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.cscli.hub_branch`

The git branch on which cscli is going to fetch configurations.

See <https://docs.crowdsec.net/docs/configuration/crowdsec_configuration/#hub_branch> for more information.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.db_config.db_path`

The path to the database file (only if the type of database is `sqlite`) or path to socket file (only if the type of database is `mysql|pgx`)

**Type:** `absolute path`

**Default:**

```nix
${config.services.crowdsec.settings.config.config_paths.data_dir}/crowdsec.db
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.db_config.type`

The database type

**Type:** `one of "sqlite", "mysql", "pgx", "postgresql"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.plugin_config.group`

The group to run crowdsec plugins as

**Type:** `string`

**Default:**

```nix
${config.services.crowdsec.group}
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.config.plugin_config.user`

The user to run crowdsec plugins as

**Type:** `string`

**Default:**

```nix
${config.services.crowdsec.user}
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.console`

Console Configuration attributes

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.console.configuration`

Attributes inside the console.yaml file.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  share_context = false;
  share_custom = false;
  share_manual_decisions = false;
  share_tainted = false;
}
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.console.enrollKeyFile`

The Console Token file to use. The file should just contain the token in the first line of the file like this:

```
hiIamAToken
```

Normally you would do `cscli enroll <token>`, but you can put the token in a file instead and pass the path of that file to this option.

The token is available by clicking the "Enroll command" button at <https://app.crowdsec.net/security-engines?distribution=linux>

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/crowdsec/console_token.txt"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.contexts`

A list of additional contexts to specify.

See <https://docs.crowdsec.net/docs/next/log_processor/alert_context/intro> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    context = {
      method = [
        "evt.Meta.http_verb"
      ];
      status = [
        "evt.Meta.http_status"
      ];
      target_uri = [
        "evt.Meta.http_path"
      ];
      user_agent = [
        "evt.Meta.http_user_agent"
      ];
    };
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.notifications`

A list of notifications to enable and use in your profiles. Note that for now, only the plugins shipped by default with CrowdSec are supported.

See <https://docs.crowdsec.net/docs/next/local_api/notification_plugins/intro> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    log_level = "info";
    method = "POST";
    name = "default_http_notification";
    type = "http";
    url = "https://example.com/hook";
    yaml = ''
      {{.|toJson}}
    '';
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.parsers`

The set of parser specifications.

See <https://docs.crowdsec.net/docs/next/log_processor/parsers/intro/> for details.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.parsers.s00Raw`

A list of stage s00-raw specifications. Most of the time, those are already included in the hub, but are presented here anyway.

See <https://docs.crowdsec.net/docs/next/log_processor/parsers/intro/#s00-raw> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.parsers.s01Parse`

A list of stage s01-parse specifications.

See <https://docs.crowdsec.net/docs/next/log_processor/parsers/intro/#s01-parse> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    debug = true;
    description = "Parsing custom service logs";
    filter = "1=1";
    grok = {
      apply_on = "message";
      pattern = "^%{DATA:some_data}$";
    };
    name = "example/custom-service-logs";
    onsuccess = "next_stage";
    statics = [
      {
        parsed = "is_my_custom_service";
        value = "yes";
      }
    ];
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.parsers.s02Enrich`

A list of stage s02-enrich specifications. Inside this list, you can specify Parser Whitelists.

See <https://docs.crowdsec.net/docs/next/log_processor/parsers/intro/#s01-parse> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    description = "Whitelist parse events from my IPs";
    name = "myips/whitelist";
    whitelist = {
      cidr = [
        "1.2.3.0/24"
      ];
      ip = [
        "1.2.3.4"
      ];
      reason = "My IP ranges";
    };
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.patterns`

A list of files containing custom grok patterns.

See <https://docs.crowdsec.net/docs/next/log_processor/parsers/yaml/#patterns-documentation> for more details.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ (pkgs.writeTextDir "custom_service_logs" (builtins.readFile ./custom_service_logs)) ]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.postOverflows`

The set of Postoverflows specifications.

See <https://docs.crowdsec.net/docs/next/log_processor/parsers/intro#postoverflows> for details.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.postOverflows.s01Whitelist`

A list of stage s01-whitelist specifications. Inside this list, you can specify Postoverflows Whitelists.

See <https://docs.crowdsec.net/docs/next/log_processor/parsers/intro/#postoverflows> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    description = "Whitelist my reverse DNS";
    name = "postoverflows/whitelist_my_dns_domain";
    whitelist = {
      expression = [
        "evt.Enriched.reverse_dns endsWith '.local.'"
      ];
      reason = "Don't ban me";
    };
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.profiles`

A list of profiles to enable.

See <https://docs.crowdsec.net/u/getting_started/post_installation/profiles> for more details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[
  {
    decisions = [
      {
        duration = "4h";
        type = "ban";
      }
    ];
    filters = [
      "Alert.Remediation == true && Alert.GetScope() == 'Ip'"
    ];
    name = "default_ip_remediation";
    on_success = "break";
  }
  {
    decisions = [
      {
        duration = "4h";
        type = "ban";
      }
    ];
    filters = [
      "Alert.Remediation == true && Alert.GetScope() == 'Range'"
    ];
    name = "default_range_remediation";
    on_success = "break";
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.scenarios`

A list of scenarios specifications.

See <https://docs.crowdsec.net/docs/next/log_processor/scenarios/create/> for details.

**Type:** `list of (YAML 1.1 value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    capacity = 5;
    description = "Detect myservice bruteforce";
    filter = "evt.Meta.log_type == 'myservice_failed_auth'";
    groupby = "evt.Meta.source_ip";
    leakspeed = "10s";
    name = "crowdsecurity/myservice-bf";
    type = "leaky";
  }
]
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.settings.simulation`

Attributes inside the simulation.yaml file.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  simulation = false;
}
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)

## `services.crowdsec.user`

The user to run crowdsec as

**Type:** `string`

**Default:**

```nix
"crowdsec"
```

**Declared in:** [nixos/modules/services/security/crowdsec](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec)
