---
title: "services.networkd-dispatcher"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.networkd-dispatcher"
license: "MIT"
options: 5
---

# services.networkd-dispatcher

## `services.networkd-dispatcher.enable`

Whether to enable Networkd-dispatcher service for systemd-networkd connection status change. See [upstream instructions](https://gitlab.com/craftyguy/networkd-dispatcher) for usage .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/networkd-dispatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkd-dispatcher.nix)

## `services.networkd-dispatcher.extraArgs`

Extra arguments to pass to the networkd-dispatcher command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/networkd-dispatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkd-dispatcher.nix)

## `services.networkd-dispatcher.rules`

Declarative configuration of networkd-dispatcher rules. See [upstream instructions](https://gitlab.com/craftyguy/networkd-dispatcher) for an introduction and example scripts.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "restart-tor" = {
    onState = ["routable" "off"];
    script = ''
      #!${pkgs.runtimeShell}
      if [[ $IFACE == "wlan0" && $AdministrativeState == "configured" ]]; then
        echo "Restarting Tor ..."
        systemctl restart tor
      fi
      exit 0
    '';
  };
};
```

**Declared in:** [nixos/modules/services/networking/networkd-dispatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkd-dispatcher.nix)

## `services.networkd-dispatcher.rules.<name>.onState`

List of names of the systemd-networkd operational states which should trigger the script. See [`networkctl(1)`](https://www.freedesktop.org/software/systemd/man/networkctl.html) for a description of the specific state type.

**Type:** `list of (one of "routable", "dormant", "no-carrier", "off", "carrier", "degraded", "configuring", "configured", "enslaved")`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/networkd-dispatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkd-dispatcher.nix)

## `services.networkd-dispatcher.rules.<name>.script`

Shell commands executed on specified operational states.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/networking/networkd-dispatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkd-dispatcher.nix)
