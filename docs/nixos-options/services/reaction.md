---
title: "services.reaction"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.reaction"
license: "MIT"
options: 14
---

# services.reaction

## `services.reaction.enable`

Whether to enable enable reaction.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.package`

The reaction package to use.

**Type:** `package`

**Default:**

```nix
pkgs.reaction
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.checkConfig`

Check the syntax of the configuration files at build time

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.loglevel`

reaction's loglevel. One of DEBUG, INFO, WARN, ERROR.

**Type:** `null or one of "DEBUG", "INFO", "WARN", "ERROR"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.runAsRoot`

Whether to run reaction as root. Defaults to false, where an unprivileged reaction user is created.

Be sure to give it sufficient permissions. Example config permitting `iptables` and `journalctl` use

```nix
{
  # allows reading journal logs of processess
  users.users.reaction.extraGroups = [ "systemd-journal" ];

  # allows modifying ip firewall rules
  systemd.services.reaction.unitConfig.ConditionCapability = "CAP_NET_ADMIN";
  systemd.services.reaction.serviceConfig = {
    CapabilityBoundingSet = [ "CAP_NET_ADMIN" ];
    AmbientCapabilities = [ "CAP_NET_ADMIN" ];
  };

  # optional, if more control over ssh logs is needed
  services.openssh.settings.LogLevel = lib.mkDefault "VERBOSE";
}
```

```nix
# core ipset plugin requires these if running as non-root
systemd.services.reaction.serviceConfig = {
  CapabilityBoundingSet = [
    "CAP_NET_ADMIN"
    "CAP_NET_RAW"
    "CAP_DAC_READ_SEARCH" # for journalctl
  ];
  AmbientCapabilities = [
    "CAP_NET_ADMIN"
    "CAP_NET_RAW"
    "CAP_DAC_READ_SEARCH"
  ];
};
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.settings`

Configuration for reaction. See the [wiki](https://framagit.org/ppom/reaction-wiki).

The settings are written as a YAML file.

Can be used in combination with `settingsFiles` option, both will be present in the configuration directory.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.settings.plugins`

Nixpkgs provides a `reaction-plugins` package set which includes both offical and community plugins for reaction.

To use the plugins in your module configuration, in `settings.plugins` you can use for e.g. `${lib.getExe reaction-plugins.reaction-plugin-ipset}` See https://reaction.ppom.me/plugins/ to configure plugins.

**Type:** `attribute set of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.settings.plugins.<name>.enable`

enable reaction-plugin-‹name›

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.settings.plugins.<name>.check_root`

Whether reaction must check that the executable is owned by root

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.settings.plugins.<name>.path`

path to the plugin binary

**Type:** `string`

**Default:**

```nix
${cfg.package.plugins."reaction-plugin-‹name›"}/bin/reaction-plugin-‹name›
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.settings.plugins.<name>.systemd`

Whether reaction must isolate the plugin using systemd's run0

**Type:** `boolean`

**Default:**

```nix
"config.services.reaction.runAsRoot"
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.settings.plugins.<name>.systemd_options`

A key-value map of systemd options. Keys must be strings and values must be string arrays.

See `man systemd.directives` for all supported options, and particularly options in `man systemd.exec`

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.settingsFiles`

Configuration for reaction, see the [wiki](https://framagit.org/ppom/reaction-wiki).

reaction supports JSON, YAML and JSONnet. For those who prefer to take advantage of JSONnet rather than Nix.

Can be used in combination with `settings` option, both will be present in the configuration directory.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)

## `services.reaction.stopForFirewall`

Whether to stop reaction when reloading the firewall.

The presence of a reaction chain in the INPUT table may cause the firewall reload to fail. One can alternatively cherry-pick the right iptables commands to execute before and after the firewall

```nix
{
  systemd.services.firewall.serviceConfig = {
    ExecStopPre = [ "${pkgs.iptables}/bin/iptables -w -D INPUT -p all -j reaction" ];
    ExecStartPost = [ "${pkgs.iptables}/bin/iptables -w -I INPUT -p all -j reaction" ];
  };
}
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/reaction.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/reaction.nix)
