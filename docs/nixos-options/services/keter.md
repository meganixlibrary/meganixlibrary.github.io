---
title: "services.keter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.keter"
license: "MIT"
options: 14
---

# services.keter

## `services.keter.enable`

Whether to enable keter, a web app deployment manager. Note that this module only support loading of webapps: Keep an old app running and swap the ports when the new one is booted .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.package`

The keter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.haskellPackages.keter
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.bundle.appName`

The name keter assigns to this bundle

**Type:** `string`

**Default:**

```nix
"myapp"
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.bundle.domain`

The domain keter will bind to

**Type:** `string`

**Default:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.bundle.executable`

The executable to be run

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.bundle.publicScript`

Allows loading of public environment variables, these are emitted to the log so it shouldn't contain secrets.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"ADMIN_EMAIL=hi@example.com"
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.bundle.secretScript`

Allows loading of private environment variables

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"MY_AWS_KEY=$(cat /run/keys/AWS_ACCESS_KEY_ID)"
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.globalKeterConfig`

Global config for keter, see <https://github.com/snoyberg/keter/blob/master/etc/keter-config.yaml> for reference

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.globalKeterConfig.ip-from-header`

You want that ip-from-header in the nginx setup case. It allows nginx setting the original ip address rather then it being localhost (due to reverse proxying)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.globalKeterConfig.listeners`

You want that ip-from-header in the nginx setup case. It allows nginx setting the original ip address rather then it being localhost (due to reverse proxying). However if you configure keter to accept connections directly you may want to set this to false.

**Type:** `list of (submodule)`

**Default:**

```nix
[
  {
    host = "*";
    port = 6981;
  }
]
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.globalKeterConfig.listeners.*.host`

host

**Type:** `string`

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.globalKeterConfig.listeners.*.port`

port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.globalKeterConfig.rotate-logs`

emits keter logs and it's applications to stderr. which allows journald to capture them. Set to true to let keter put the logs in files (useful on non systemd systems, this is the old approach where keter handled log management)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)

## `services.keter.root`

Mutable state folder for keter

**Type:** `string`

**Default:**

```nix
"/var/lib/keter"
```

**Declared in:** [nixos/modules/services/web-servers/keter](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/keter)
