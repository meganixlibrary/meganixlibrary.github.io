---
title: "services.journalwatch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.journalwatch"
license: "MIT"
options: 12
---

# services.journalwatch

## `services.journalwatch.enable`

If enabled, periodically check the journal with journalwatch and report the results by mail.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.package`

The journalwatch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.journalwatch
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.accuracy`

The time window around the interval in which the journalwatch run will be scheduled.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"10min"
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.extraConfig`

Extra lines to be added verbatim to the journalwatch/config configuration file. You can add any commandline argument to the config, without the '--'. See `journalwatch --help` for all arguments and their description.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.filterBlocks`

filterBlocks can be defined to blacklist journal messages which are not errors. Each block matches on a log entry field, and the filters in that block then are matched against all messages with a matching log entry field.

All messages whose PRIORITY is at least 6 (INFO) are processed by journalwatch. If you don't specify any filterBlocks, PRIORITY is reduced to 5 (NOTICE) by default.

All regular expressions are extended Python regular expressions, for details see: http://doc.pyschools.com/html/regex.html

**Type:** `list of (submodule)`

**Default:**

```nix
[
  {
    filters = ''
      (Stopped|Stopping|Starting|Started) .*
      (Created slice|Removed slice) user-\d*\.slice\.
      Received SIGRTMIN\+24 from PID .*
      (Reached target|Stopped target) .*
      Startup finished in \d*ms\.
    '';
    match = "SYSLOG_IDENTIFIER = systemd";
  }
]
```

**Example:**

```nix
[
  {
    filters = ''
      New session [a-z]?\d+ of user \w+\.
      Removed session [a-z]?\d+\.
    '';
    match = "_SYSTEMD_UNIT = systemd-logind.service";
  }
  {
    filters = ''
      pam_unix\(crond:session\): session (opened|closed) for user \w+
      \(\w+\) CMD .*
    '';
    match = "SYSLOG_IDENTIFIER = /(CROND|crond)/";
  }
]
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.filterBlocks.*.filters`

The filters to apply on all messages which satisfy `match`. Any of those messages that match any specified filter will be removed from journalwatch's output. Each filter is an extended Python regular expression. You can specify multiple filters and separate them by newlines. Lines starting with '#' are comments. Inline-comments are not permitted.

**Type:** `string`

**Example:**

```nix
''
  (Stopped|Stopping|Starting|Started) .*
  (Reached target|Stopped target) .*
''
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.filterBlocks.*.match`

Syntax: `field = value` Specifies the log entry `field` this block should apply to. If the `field` of a message matches this `value`, this patternBlock's `filters` are applied. If `value` starts and ends with a slash, it is interpreted as an extended python regular expression, if not, it's an exact match. The journal fields are explained in [`systemd.journal-fields(7)`](https://www.freedesktop.org/software/systemd/man/systemd.journal-fields.html).

**Type:** `string`

**Example:**

```nix
"SYSLOG_IDENTIFIER = systemd"
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.interval`

How often to run journalwatch.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.mailBinary`

Sendmail-compatible binary to be used to send the messages.

**Type:** `absolute path`

**Default:**

```nix
"/run/wrappers/bin/sendmail"
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.mailFrom`

Mail address to send journalwatch reports from.

**Type:** `string`

**Default:**

```nix
"journalwatch@${config.networking.hostName}"
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.mailTo`

Mail address to send journalwatch reports to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)

## `services.journalwatch.priority`

Lowest priority of message to be considered. A value between 7 ("debug"), and 0 ("emerg"). Defaults to 6 ("info"). If you don't care about anything with "info" priority, you can reduce this to e.g. 5 ("notice") to considerably reduce the amount of messages without needing many `filterBlocks`.

**Type:** `integer between 0 and 7 (both inclusive)`

**Default:**

```nix
6
```

**Declared in:** [nixos/modules/services/logging/journalwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalwatch.nix)
