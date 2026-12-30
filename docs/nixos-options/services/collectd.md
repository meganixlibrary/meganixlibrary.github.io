---
title: "services.collectd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.collectd"
license: "MIT"
options: 11
---

# services.collectd

## `services.collectd.enable`

Whether to enable collectd agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.package`

The collectd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.collectd
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.autoLoadPlugin`

Enable plugin autoloading.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.buildMinimalPackage`

Build a minimal collectd package with only the configured `services.collectd.plugins`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.dataDir`

Data directory for collectd agent.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/collectd"
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.extraConfig`

Extra configuration for collectd. Use mkBefore to add lines before the default config, and mkAfter to add them below.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.finalPackage`

The final package being used after applying plugins and minimalPackage.

**Type:** `unspecified value` (read only)

**Default:**

```nix
if config.services.collectd.buildMinimalPackage then
  cfg.package.override {
    enabledPlugins = [ "syslog" ] ++ builtins.attrNames cfg.plugins;
  }
else
  cfg.package
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.include`

Additional paths to load config from.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.plugins`

Attribute set of plugin names to plugin config segments

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cpu = "";
  memory = "";
  network = "Server 192.168.1.1 25826";
}
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.user`

User under which to run collectd.

**Type:** `null or string`

**Default:**

```nix
"collectd"
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)

## `services.collectd.validateConfig`

Validate the syntax of collectd configuration file at build time. Disable this if you use the Include directive on files unavailable in the build sandbox, or when cross-compiling.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/collectd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/collectd.nix)
