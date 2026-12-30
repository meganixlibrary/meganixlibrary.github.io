---
title: "services.rathole"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rathole"
license: "MIT"
options: 5
---

# services.rathole

## `services.rathole.enable`

Whether to enable Rathole.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/rathole.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rathole.nix)

## `services.rathole.package`

The rathole package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rathole
```

**Declared in:** [nixos/modules/services/networking/rathole.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rathole.nix)

## `services.rathole.credentialsFile`

Path to a TOML file to be merged with the settings. Useful to set secret config parameters like tokens, which should not appear in the Nix Store.

**Type:** `absolute path`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/var/lib/secrets/rathole/config.toml"
```

**Declared in:** [nixos/modules/services/networking/rathole.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rathole.nix)

## `services.rathole.role`

Select whether rathole needs to be run as a `client` or a `server`. Server is a machine with a public IP and client is a device behind NAT, but running some services that need to be exposed to the Internet.

**Type:** `one of "server", "client"`

**Declared in:** [nixos/modules/services/networking/rathole.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rathole.nix)

## `services.rathole.settings`

Rathole configuration, for options reference see the [example](https://github.com/rapiz1/rathole?tab=readme-ov-file#configuration) on GitHub. Both server and client configurations can be specified at the same time, regardless of the selected role.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  server = {
    bind_addr = "0.0.0.0:2333";
    services = {
      my_nas_ssh = {
        bind_addr = "0.0.0.0:5202";
        token = "use_a_secret_that_only_you_know";
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/rathole.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rathole.nix)
