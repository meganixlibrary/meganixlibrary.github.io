---
title: "services.syslogd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.syslogd"
license: "MIT"
options: 6
---

# services.syslogd

## `services.syslogd.enable`

Whether to enable syslogd. Note that systemd also logs syslog messages, so you normally don't need to run syslogd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/syslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslogd.nix)

## `services.syslogd.enableNetworkInput`

Accept logging through UDP. Option -r of `syslogd(8)`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/syslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslogd.nix)

## `services.syslogd.defaultConfig`

The default `syslog.conf` file configures a fairly standard setup of log files, which can be extended by means of `extraConfig`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  # Send emergency messages to all users.
  *.emerg                       *
  
  # "local1" is used for dhcpd messages.
  local1.*                     -/var/log/dhcpd
  
  mail.*                       -/var/log/mail
  
  *.=warning;*.=err            -/var/log/warn
  *.crit                        /var/log/warn
  
  *.*;mail.none;local1.none    -/var/log/messages
''
```

**Declared in:** [nixos/modules/services/logging/syslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslogd.nix)

## `services.syslogd.extraConfig`

Additional text appended to `syslog.conf`, i.e. the contents of `defaultConfig`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"news.* -/var/log/news"
```

**Declared in:** [nixos/modules/services/logging/syslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslogd.nix)

## `services.syslogd.extraParams`

Additional parameters passed to `syslogd`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-m 0"
]
```

**Declared in:** [nixos/modules/services/logging/syslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslogd.nix)

## `services.syslogd.tty`

The tty device on which syslogd will print important log messages. Leave this option blank to disable tty logging.

**Type:** `string`

**Default:**

```nix
"tty10"
```

**Declared in:** [nixos/modules/services/logging/syslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslogd.nix)
