---
title: "services.dnsproxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dnsproxy"
license: "MIT"
options: 4
---

# services.dnsproxy

## `services.dnsproxy.enable`

Whether to enable dnsproxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dnsproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsproxy.nix)

## `services.dnsproxy.package`

The dnsproxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dnsproxy
```

**Declared in:** [nixos/modules/services/networking/dnsproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsproxy.nix)

## `services.dnsproxy.flags`

A list of extra command-line flags to pass to dnsproxy. For details on the available options, see <https://github.com/AdguardTeam/dnsproxy#usage>. Keep in mind that options passed through command-line flags override config options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--upstream=1.1.1.1:53"
]
```

**Declared in:** [nixos/modules/services/networking/dnsproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsproxy.nix)

## `services.dnsproxy.settings`

Contents of the `config.yaml` config file. The `--config-path` argument will only be passed if this set is not empty.

See <https://github.com/AdguardTeam/dnsproxy/blob/master/config.yaml.dist>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bootstrap = [
    "8.8.8.8:53"
  ];
  listen-addrs = [
    "0.0.0.0"
  ];
  listen-ports = [
    53
  ];
  upstream = [
    "1.1.1.1:53"
  ];
}
```

**Declared in:** [nixos/modules/services/networking/dnsproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsproxy.nix)
