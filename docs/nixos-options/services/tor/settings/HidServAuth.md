---
title: "services.tor.settings.HidServAuth"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tor.settings.HidServAuth"
license: "MIT"
options: 3
part_of: "services/tor/settings.md"
---

# services.tor.settings.HidServAuth

## `services.tor.settings.HidServAuth`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HidServAuth).

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    auth = "xxxxxxxxxxxxxxxxxxxxxx";
    onion = "xxxxxxxxxxxxxxxx.onion";
  }
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.HidServAuth.*.auth`

Authentication cookie.

**Type:** `string matching the pattern [A-Za-z0-9+/]{22}`

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.HidServAuth.*.onion`

Onion address.

**Type:** `string matching the pattern [a-z2-7]{16}\.onion`

**Example:**

```nix
"xxxxxxxxxxxxxxxx.onion"
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)
