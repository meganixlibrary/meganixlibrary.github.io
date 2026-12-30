---
title: "services.immich-kiosk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.immich-kiosk"
license: "MIT"
options: 6
---

# services.immich-kiosk

## `services.immich-kiosk.enable`

Whether to enable Immich Kiosk slideshow service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immich-kiosk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-kiosk.nix)

## `services.immich-kiosk.package`

The immich-kiosk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.immich-kiosk
```

**Declared in:** [nixos/modules/services/web-apps/immich-kiosk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-kiosk.nix)

## `services.immich-kiosk.openFirewall`

Whether to open the firewall for the immich-kiosk port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/immich-kiosk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-kiosk.nix)

## `services.immich-kiosk.settings`

Configuration for immich-kiosk. See <https://docs.immichkiosk.app/configuration/> for available options. Secret values can be loaded from files using `._secret = "/path/to/secret";`.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  immich_url = "https://immich.example.com";
  immich_api_key._secret = "/run/secrets/immich-kiosk-api-key";
  albums = [
    "4fa933cf-051f-4621-9ac7-8d06776c261c"
    "6466548c-4995-4fb5-ab1f-f63cc9ff3e5f"
  ];
  duration = 30;
  layout = "splitview";
  disable_ui = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/immich-kiosk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-kiosk.nix)

## `services.immich-kiosk.settings.immich_url`

URL of the immich instance.

**Type:** `string`

**Default:**

```nix
config.services.immich.settings.server.externalDomain
```

**Declared in:** [nixos/modules/services/web-apps/immich-kiosk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-kiosk.nix)

## `services.immich-kiosk.settings.kiosk.port`

Port on which immich-kiosk will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/immich-kiosk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-kiosk.nix)
