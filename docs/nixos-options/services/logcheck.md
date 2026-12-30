---
title: "services.logcheck"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.logcheck"
license: "MIT"
options: 16
---

# services.logcheck

## `services.logcheck.enable`

Whether to enable logcheck cron job, to mail anomalies in the system logfiles to the administrator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.config`

Config options that you would like in logcheck.conf.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
"FQDN=1"
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.extraGroups`

Extra groups for the logcheck user, for example to be able to use sendmail, or to access certain log files.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "postdrop"
  "mongodb"
]
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.extraRulesDirs`

Directories with extra rules.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/etc/logcheck"
]
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.files`

Which log files to check.

**Type:** `list of absolute path`

**Default:**

```nix
[
  "/var/log/messages"
]
```

**Example:**

```nix
[
  "/var/log/messages"
  "/var/log/mail"
]
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.ignore`

This option defines extra ignore rules.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.ignore.<name>.level`

Set the logcheck level.

**Type:** `one of "workstation", "server", "paranoid"`

**Default:**

```nix
"server"
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.ignore.<name>.regex`

Regex specifying which log lines to ignore.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.ignoreCron`

This option defines extra ignore rules for cronjobs.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.ignoreCron.<name>.cmdline`

Command line for the cron job. Will be turned into a regex for the logcheck ignore rule.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.ignoreCron.<name>.timeArgs`

"min hr dom mon dow" crontab time args, to auto-create a cronjob too. Leave at null to not do this and just add a logcheck ignore rule.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"02 06 * * *"
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.ignoreCron.<name>.user`

User that runs the cronjob.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.level`

Set the logcheck level. Either "workstation", "server", or "paranoid".

**Type:** `string`

**Default:**

```nix
"server"
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.mailTo`

Email address to send reports to.

**Type:** `string`

**Default:**

```nix
"root"
```

**Example:**

```nix
"you@domain.com"
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.timeOfDay`

Time of day to run logcheck. A logcheck will be scheduled at xx:02 each day. Leave default (\*) to run every hour. Of course when nothing special was logged, logcheck will be silent.

**Type:** `string`

**Default:**

```nix
"*"
```

**Example:**

```nix
"6"
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)

## `services.logcheck.user`

Username for the logcheck user.

**Type:** `string`

**Default:**

```nix
"logcheck"
```

**Declared in:** [nixos/modules/services/logging/logcheck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/logcheck.nix)
