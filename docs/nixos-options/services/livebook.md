---
title: "services.livebook"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.livebook"
license: "MIT"
options: 5
---

# services.livebook

## `services.livebook.enableUserService`

Whether to enable a user service for Livebook.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/livebook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/livebook.nix)

## `services.livebook.package`

The livebook package to use.

**Type:** `package`

**Default:**

```nix
pkgs.livebook
```

**Declared in:** [nixos/modules/services/development/livebook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/livebook.nix)

## `services.livebook.environment`

Environment variables to set.

Livebook is configured through the use of environment variables. The available configuration options can be found in the [Livebook documentation](https://hexdocs.pm/livebook/readme.html#environment-variables).

Note that all environment variables set through this configuration parameter will be readable by anyone with access to the host machine. Therefore, sensitive information like `LIVEBOOK_PASSWORD` or `LIVEBOOK_COOKIE` should never be set using this configuration option, but should instead use [`services.livebook.environmentFile`](#serviceslivebookenvironmentfile). See the documentation for that option for more information.

Any environment variables specified in the [`services.livebook.environmentFile`](#serviceslivebookenvironmentfile) will supersede environment variables specified in this option.

**Type:** `attribute set of (null or boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LIVEBOOK_PORT = 8080;
}
```

**Declared in:** [nixos/modules/services/development/livebook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/livebook.nix)

## `services.livebook.environmentFile`

Additional environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets like `LIVEBOOK_PASSWORD` (which is used to specify the password needed to access the livebook site) or `LIVEBOOK_COOKIE` (which is used to specify the [cookie](https://www.erlang.org/doc/reference_manual/distributed.html#security) used to connect to the running Elixir system) may be passed to the service without making them readable to everyone with access to systemctl by using this configuration parameter.

Note that this file needs to be available on the host on which `livebook` is running.

For security purposes, this file should contain at least `LIVEBOOK_PASSWORD` or `LIVEBOOK_TOKEN_ENABLED=false`.

See the [Livebook documentation](https://hexdocs.pm/livebook/readme.html#environment-variables) and the [`services.livebook.environment`](#serviceslivebookenvironment) configuration parameter for further options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/livebook.env"
```

**Declared in:** [nixos/modules/services/development/livebook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/livebook.nix)

## `services.livebook.extraPackages`

Extra packages to make available to the Livebook service.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ gcc gnumake ]
```

**Declared in:** [nixos/modules/services/development/livebook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/livebook.nix)
