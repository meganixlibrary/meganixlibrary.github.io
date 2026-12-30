---
title: "services.rspamd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rspamd"
license: "MIT"
options: 26
---

# services.rspamd

## `services.rspamd.enable`

Whether to enable rspamd, the Rapid spam filtering system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.package`

The rspamd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rspamd
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.debug`

Whether to run the rspamd daemon in debug mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.extraArgs`

A list of extra command line arguments to pass to rspamd. Check `rspamd --help` for possible arguments.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--var=RBL_API_KEY=\${RBL_API_KEY}"
]
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.extraConfig`

Extra configuration to add at the end of the rspamd configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.group`

Group to use when no root privileges are required.

**Type:** `string`

**Default:**

```nix
"rspamd"
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.localLuaRules`

Path of file to link to `/etc/rspamd/rspamd.local.lua` for local rules written in Lua

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.locals`

Local configuration files, written into `/etc/rspamd/local.d/{name}`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "redis.conf".source = "/nix/store/.../etc/dir/redis.conf";
  "arc.conf".text = "allow_envfrom_empty = true;";
}
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.locals.<name>.enable`

Whether this file locals should be generated. This option allows specific locals files to be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.locals.<name>.source`

Path of the source file.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.locals.<name>.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.overrides`

Overridden configuration files, written into `/etc/rspamd/override.d/{name}`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "redis.conf".source = "/nix/store/.../etc/dir/redis.conf";
  "arc.conf".text = "allow_envfrom_empty = true;";
}
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.overrides.<name>.enable`

Whether this file overrides should be generated. This option allows specific overrides files to be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.overrides.<name>.source`

Path of the source file.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.overrides.<name>.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.postfix.enable`

Add rspamd milter to postfix main.conf

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.postfix.config`

Addon to postfix configuration

**Type:** `attribute set of (boolean or string or list of string)`

**Default:**

```nix
{
  non_smtpd_milters = [
    "unix:/run/rspamd/rspamd-milter.sock"
  ];
  smtpd_milters = [
    "unix:/run/rspamd/rspamd-milter.sock"
  ];
}
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.user`

User to use when no root privileges are required.

**Type:** `string`

**Default:**

```nix
"rspamd"
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.workers`

Attribute set of workers to start.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  controller = { };
  normal = { };
}
```

**Example:**

```nix
{
  normal = {
    includes = [ "$CONFDIR/worker-normal.inc" ];
    bindSockets = [{
      socket = "/run/rspamd/rspamd.sock";
      mode = "0660";
      owner = "${config.services.rspamd.user}";
      group = "${config.services.rspamd.group}";
    }];
  };
  controller = {
    includes = [ "$CONFDIR/worker-controller.inc" ];
    bindSockets = [ "[::1]:11334" ];
  };
}
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.workers.<name>.enable`

Whether to run the rspamd worker.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.workers.<name>.bindSockets`

List of sockets to listen, in format acceptable by rspamd

**Type:** `list of (string or (submodule))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    mode = "0666";
    owner = "rspamd";
    socket = "/run/rspamd.sock";
  }
  "*:11333"
]
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.workers.<name>.count`

Number of worker instances to run

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.workers.<name>.extraConfig`

Additional entries to put verbatim into worker section of rspamd config file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.workers.<name>.includes`

List of files to include in configuration

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.workers.<name>.name`

Name of the worker

**Type:** `null or string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)

## `services.rspamd.workers.<name>.type`

The type of this worker. The type `proxy` is deprecated and only kept for backwards compatibility and should be replaced with `rspamd_proxy`.

**Type:** `null or one of "normal", "controller", "fuzzy", "rspamd_proxy", "lua", "proxy"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/rspamd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd.nix)
