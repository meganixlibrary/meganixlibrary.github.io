---
title: "services.opensnitch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opensnitch"
license: "MIT"
options: 11
---

# services.opensnitch

## `services.opensnitch.enable`

Whether to enable Opensnitch application firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.package`

The opensnitch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opensnitch
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.configFile`

Path to JSON config file. See: <https://github.com/evilsocket/opensnitch/blob/master/daemon/data/default-config.json> If this option is set, it will override any configuration done in options.services.opensnitch.settings.

**Type:** `absolute path`

**Default:**

JSON file generated from [`services.opensnitch.settings`](#servicesopensnitchsettings)

**Example:**

```nix
"/etc/opensnitchd/default-config.json"
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.rules`

Declarative configuration of firewall rules. All rules will be stored in `/var/lib/opensnitch/rules` by default. Rules path can be configured with `settings.Rules.Path`. See [upstream documentation](https://github.com/evilsocket/opensnitch/wiki/Rules) for available options.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "tor" = {
    "name" = "tor";
    "enabled" = true;
    "action" = "allow";
    "duration" = "always";
    "operator" = {
      "type" ="simple";
      "sensitive" = false;
      "operand" = "process.path";
      "data" = "${lib.getBin pkgs.tor}/bin/tor";
    };
  };
};
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.settings`

opensnitchd configuration. Refer to [upstream documentation](https://github.com/evilsocket/opensnitch/wiki/Configurations) for details on supported values.

**Type:** `open submodule of (JSON value)`

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.settings.Audit.AudispSocketPath`

Configure audit socket path. Used when `settings.ProcMonitorMethod` is set to `audit`.

**Type:** `absolute path`

**Default:**

```nix
"/run/audit/audispd_events"
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.settings.Ebpf.ModulesPath`

Configure eBPF modules path. Used when `settings.ProcMonitorMethod` is set to `ebpf`.

**Type:** `null or absolute path`

**Default:**

```nix
if cfg.settings.ProcMonitorMethod == "ebpf" then
  "${config.boot.kernelPackages.opensnitch-ebpf}/etc/opensnitchd"
else null;
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.settings.Firewall`

Which firewall backend to use. `nftables` ruleset can be used for `iptables` firewall too, if `iptables` is built with nftables compatibility.

**Type:** `one of "iptables", "nftables"`

**Default:**

```nix
"nftables"
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.settings.ProcMonitorMethod`

Which process monitoring method to use.

**Type:** `one of "ebpf", "proc", "ftrace", "audit"`

**Default:**

```nix
"ebpf"
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.settings.Rules.Path`

Path to the directory where firewall rules can be found and will get stored by the NixOS module.

**Type:** `absolute path not in the Nix store`

**Default:**

```nix
"/var/lib/opensnitch/rules"
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)

## `services.opensnitch.upstreamDefaults`

Whether to base the config declared in [`services.opensnitch.settings`](#servicesopensnitchsettings) on the upstream example config (<https://github.com/evilsocket/opensnitch/blob/master/daemon/data/default-config.json>)

Disable this if you want to declare your opensnitch config from scratch.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/opensnitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/opensnitch.nix)
