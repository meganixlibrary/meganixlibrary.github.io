---
title: "services.blendfarm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.blendfarm"
license: "MIT"
options: 11
---

# services.blendfarm

## `services.blendfarm.enable`

Whether to enable Blendfarm, a render farm management software for Blender.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.package`

The blendfarm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.blendfarm
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.basicSecurityPasswordFile`

Path to the password file the client needs to connect to the server. The password must not contain a forward slash.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.blenderPackage`

The blender package to use.

**Type:** `package`

**Default:**

```nix
pkgs.blender
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.group`

Group under which blendfarm runs.

**Type:** `string`

**Default:**

```nix
"blendfarm"
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.openFirewall`

Whether to enable allowing blendfarm network access through the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.serverConfig`

Server configuration

**Type:** `open submodule of attribute set of anything`

**Default:**

```nix
{
  BasicSecurityPassword = null;
  BroadcastPort = 16342;
  BypassScriptUpdate = false;
  Port = 15000;
}
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.serverConfig.BroadcastPort`

Default port blendfarm server advertises itself on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
16342
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.serverConfig.BypassScriptUpdate`

Prevents blendfarm from replacing the .py self-generated scripts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.serverConfig.Port`

Default port blendfarm server listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
15000
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)

## `services.blendfarm.user`

User under which blendfarm runs.

**Type:** `string`

**Default:**

```nix
"blendfarm"
```

**Declared in:** [nixos/modules/services/misc/blenderfarm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/blenderfarm.nix)
