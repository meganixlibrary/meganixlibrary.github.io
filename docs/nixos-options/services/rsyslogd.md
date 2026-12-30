---
title: "services.rsyslogd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rsyslogd"
license: "MIT"
options: 4
---

# services.rsyslogd

## `services.rsyslogd.enable`

Whether to enable syslogd. Note that systemd also logs syslog messages, so you normally don't need to run syslogd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/rsyslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/rsyslogd.nix)

## `services.rsyslogd.defaultConfig`

The default `syslog.conf` file configures a fairly standard setup of log files, which can be extended by means of `extraConfig`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  # "local1" is used for dhcpd messages.
  local1.*                     -/var/log/dhcpd
  
  mail.*                       -/var/log/mail
  
  *.=warning;*.=err            -/var/log/warn
  *.crit                        /var/log/warn
  
  *.*;mail.none;local1.none    -/var/log/messages
''
```

**Declared in:** [nixos/modules/services/logging/rsyslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/rsyslogd.nix)

## `services.rsyslogd.extraConfig`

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

**Declared in:** [nixos/modules/services/logging/rsyslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/rsyslogd.nix)

## `services.rsyslogd.extraParams`

Additional parameters passed to `rsyslogd`.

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

**Declared in:** [nixos/modules/services/logging/rsyslogd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/rsyslogd.nix)
