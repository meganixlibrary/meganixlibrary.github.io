---
title: "services.powerdns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.powerdns"
license: "MIT"
options: 3
---

# services.powerdns

## `services.powerdns.enable`

Whether to enable PowerDNS domain name server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/powerdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/powerdns.nix)

## `services.powerdns.extraConfig`

PowerDNS configuration. Refer to <https://doc.powerdns.com/authoritative/settings.html> for details on supported values.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
"launch=bind"
```

**Declared in:** [nixos/modules/services/networking/powerdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/powerdns.nix)

## `services.powerdns.secretFile`

Environment variables from this file will be interpolated into the final config file using envsubst with this syntax: `$ENVIRONMENT` or `${VARIABLE}`. The file should contain lines formatted as `SECRET_VAR=SECRET_VALUE`. This is useful to avoid putting secrets into the nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/powerdns.env"
```

**Declared in:** [nixos/modules/services/networking/powerdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/powerdns.nix)
