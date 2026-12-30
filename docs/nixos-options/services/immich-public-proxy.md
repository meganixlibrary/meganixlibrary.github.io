---
title: "services.immich-public-proxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.immich-public-proxy"
license: "MIT"
options: 10
---

# services.immich-public-proxy

## `services.immich-public-proxy.enable`

Whether to enable Immich Public Proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.package`

The immich-public-proxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.immich-public-proxy
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.immichUrl`

URL of the Immich instance

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.openFirewall`

Whether to open the IPP port in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.port`

The port that IPP will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.publicBaseUrl`

The public URL of IPP, used to generate absolute URLs such as the `og:image` preview metadata. If unset, IPP derives it from the host header of each request, which is what you want when serving the same instance under multiple domains.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://photos.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.settings`

Configuration for IPP. See <https://github.com/alangrainger/immich-public-proxy/blob/main/README.md#additional-configuration> for options and defaults.

The upload service uses the same configuration, and reads only the `ipp.upload` options (see <https://docs.ipp.nz/config/upload-service>) and a few shared ones.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.upload.enable`

Whether to enable the IPP upload service, which lets visitors of a shared link send photos and videos into it.

The upload service must be reachable from the browser either under `/upload` on the same hostname as IPP, or on a hostname of its own, in which case `settings.ipp.uploadUrl` must be set. See <https://docs.ipp.nz/visitor-uploads> .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.upload.openFirewall`

Whether to open the upload service port in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)

## `services.immich-public-proxy.upload.port`

The port that the upload service will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3001
```

**Declared in:** [nixos/modules/services/web-apps/immich-public-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich-public-proxy.nix)
