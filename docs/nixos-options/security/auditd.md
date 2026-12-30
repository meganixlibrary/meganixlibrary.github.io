---
title: "security.auditd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.auditd"
license: "MIT"
options: 13
---

# security.auditd

## `security.auditd.enable`

Whether to enable the Linux Audit daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.package`

The auditd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.audit
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.plugins`

Plugin definitions to register with auditd

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  af_unix = {
    path = lib.getExe' config.security.auditd.package "audisp-af_unix";
    args = [
      "0640"
      "/run/audit/audispd_events"
      "string"
    ];
  };
  remote = {
    path = lib.getExe' config.security.auditd.package "audisp-remote";
    settings = { };
  };
  filter = {
    path = lib.getExe' config.security.auditd.package "audisp-filter";
    args = [
      "allowlist"
      "/etc/audit/audisp-filter.conf"
      (lib.getExe' config.security.auditd.package "audisp-syslog")
      "LOG_USER"
      "LOG_INFO"
      "interpret"
    ];
    settings = { };
  };
  syslog = {
    path = lib.getExe' config.security.auditd.package "audisp-syslog";
    args = [ "LOG_INFO" ];
  };
}
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.plugins.<name>.active`

Whether to enable this plugin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.plugins.<name>.args`

This allows you to pass arguments to the child program. Generally plugins do not take arguments and have their own config file that instructs them how they should be configured.

**Type:** `null or (list of non-empty string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.plugins.<name>.direction`

The option is dictated by the plugin. In or out are the only choices. You cannot make a plugin operate in a way it wasn't designed just by changing this option. This option is to give a clue to the event dispatcher about which direction events flow.

> **Note:** Inbound events are not supported yet.

**Type:** `one of "in", "out"`

**Default:**

```nix
"out"
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.plugins.<name>.format`

Binary passes the data exactly as the audit event dispatcher gets it from the audit daemon. The string option tells the dispatcher to completely change the event into a string suitable for parsing with the audit parsing library.

**Type:** `one of "binary", "string"`

**Default:**

```nix
"string"
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.plugins.<name>.path`

This is the absolute path to the plugin executable.

**Type:** `absolute path`

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.plugins.<name>.settings`

Plugin-specific config file to link to /etc/audit/\<plugin>.conf

**Type:** `null or (open submodule of attribute set of (null or boolean or non-empty string or absolute path or signed integer))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.plugins.<name>.type`

This tells the dispatcher how the plugin wants to be run. There is only one valid option, `always`, which means the plugin is external and should always be run. The default is `always` since there are no more builtin plugins.

**Type:** `value "always" (singular enum)` (read only)

**Default:**

```nix
"always"
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.settings`

auditd configuration file contents. See {auditd.conf} for supported values.

**Type:** `open submodule of attribute set of (null or boolean or non-empty string or absolute path or signed integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.settings.admin_space_left`

This is a numeric value in mebibytes (MiB) that tells the audit daemon when to perform a configurable action because the system is running low on disk space. This should be considered the last chance to do something before running out of disk space. The numeric value for this parameter should be lower than the number for `space_left`. You may also append a percent sign (e.g. 1%) to the number to have the audit daemon calculate the number based on the disk partition size.

**Type:** `signed integer or string matching the pattern [0-9]+%`

**Default:**

```nix
50
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)

## `security.auditd.settings.space_left`

If the free space in the filesystem containing log_file drops below this value, the audit daemon takes the action specified by `space_left_action`. If the value of `space_left` is specified as a whole number, it is interpreted as an absolute size in mebibytes (MiB). If the value is specified as a number between 1 and 99 followed by a percentage sign (e.g., 5%), the audit daemon calculates the absolute size in megabytes based on the size of the filesystem containing `log_file`. (E.g., if the filesystem containing `log_file` is 2 gibibytes in size, and `space_left` is set to 25%, then the audit daemon sets `space_left` to approximately 500 mebibytes.

> **Note:** This calculation is performed when the audit daemon starts, so if you resize the filesystem containing `log_file` while the audit daemon is running, you should send the audit daemon SIGHUP to re-read the configuration file and recalculate the correct per‐ centage.

**Type:** `signed integer or string matching the pattern [0-9]+%`

**Default:**

```nix
75
```

**Declared in:** [nixos/modules/security/auditd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/auditd.nix)
