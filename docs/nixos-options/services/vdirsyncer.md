---
title: "services.vdirsyncer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vdirsyncer"
license: "MIT"
options: 14
---

# services.vdirsyncer

## `services.vdirsyncer.enable`

Whether to enable vdirsyncer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.package`

The vdirsyncer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vdirsyncer
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs`

vdirsyncer job configurations

**Type:** `attribute set of (submodule)`

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.enable`

Whether to enable this vdirsyncer job.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.additionalGroups`

additional groups to add the dynamic user to

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.config.general`

general configuration

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.config.pairs`

vdirsyncer pair configurations

**Type:** `attribute set of (attribute set)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my_contacts = {
    a = "my_cloud_contacts";
    b = "my_local_contacts";
    collections = [ "from a" ];
    conflict_resolution = "a wins";
    metadata = [ "color" "displayname" ];
  };
};
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.config.statusPath`

vdirsyncer's status path

**Type:** `null or string`

**Default:**

```nix
/var/lib/vdirsyncer/${attrName}
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.config.storages`

vdirsyncer storage configurations

**Type:** `attribute set of (attribute set)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my_cloud_contacts = {
    type = "carddav";
    url = "https://dav.example.com/";
    read_only = true;
    username = "user";
    "password.fetch" = [ "command" "cat" "/etc/vdirsyncer/cloud.passwd" ];
  };
  my_local_contacts = {
    type = "carddav";
    url = "https://localhost/";
    username = "user";
    "password.fetch" = [ "command" "cat" "/etc/vdirsyncer/local.passwd" ];
  };
}
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.configFile`

existing configuration file

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.forceDiscover`

Run `yes | vdirsyncer discover` prior to `vdirsyncer sync`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.group`

group to run vdirsyncer as

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.timerConfig`

systemd timer configuration

**Type:** `attribute set`

**Default:**

```nix
{
  OnBootSec = "1h";
  OnUnitActiveSec = "6h";
}
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)

## `services.vdirsyncer.jobs.<name>.user`

User account to run vdirsyncer as, otherwise as a systemd dynamic user

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/vdirsyncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/vdirsyncer.nix)
