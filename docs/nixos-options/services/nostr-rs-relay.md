---
title: "services.nostr-rs-relay"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nostr-rs-relay"
license: "MIT"
options: 5
---

# services.nostr-rs-relay

## `services.nostr-rs-relay.enable`

Whether to enable nostr-rs-relay.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nostr-rs-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nostr-rs-relay.nix)

## `services.nostr-rs-relay.package`

The nostr-rs-relay package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nostr-rs-relay
```

**Declared in:** [nixos/modules/services/web-apps/nostr-rs-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nostr-rs-relay.nix)

## `services.nostr-rs-relay.dataDir`

Directory for SQLite files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/nostr-rs-relay"
```

**Declared in:** [nixos/modules/services/web-apps/nostr-rs-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nostr-rs-relay.nix)

## `services.nostr-rs-relay.port`

Listen on this port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
12849
```

**Declared in:** [nixos/modules/services/web-apps/nostr-rs-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nostr-rs-relay.nix)

## `services.nostr-rs-relay.settings`

See <https://git.sr.ht/~gheartsfield/nostr-rs-relay/#configuration> for documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/nostr-rs-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nostr-rs-relay.nix)
