---
title: "services.kavita"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kavita"
license: "MIT"
options: 9
---

# services.kavita

## `services.kavita.enable`

Whether to enable Kavita reading server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)

## `services.kavita.package`

The kavita package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kavita
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)

## `services.kavita.credentials`

Secrets that will be passed to systemd service and subsequently all placeholders in `appsettings.json` will be replaced prior to service startup.

It is not necessary to enclose the keys/placeholder values with `@` characters here.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  oidc_client_secret = "/run/secrets/kavita/client_secret";
  token_key = "/run/secrets/kavita/token_key";
}
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)

## `services.kavita.dataDir`

The directory where Kavita stores its state.

**Type:** `string`

**Default:**

```nix
"/var/lib/kavita"
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)

## `services.kavita.settings`

Kavita configuration options, as configured in `appsettings.json`.

Any configuration option that contains sensitive data should use a placeholder value (ie, `oidc_client_secret`) enclosed with an `@` character:

`services.kavita.settings.OpenIdConnectSettings.Secret = "@oidc_client_secret@";`

Then, use the placeholder as unique key and hydrate the secret using your preferred secrets management (ie, `sops-nix`):

`services.kavita.credentials."oidc_client_secret" = config.sops.secrets."client_secret".path;`

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  IpAddresses = "::2,127.0.0.2";
  OpenIdConnectSettings = {
    Authority = "https://idp.example.com";
    ClientId = "kavita";
    Enabled = true;
    Secret = "@oidc_client_secret@";
  };
  Port = 5001;
  TokenKey = "@token_key@";
}
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)

## `services.kavita.settings.IpAddresses`

IP Addresses to bind to. The default is to bind to all IPv4 and IPv6 addresses.

**Type:** `strings concatenated with ","`

**Default:**

```nix
"0.0.0.0,::"
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)

## `services.kavita.settings.Port`

Port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)

## `services.kavita.settings.TokenKey`

A secret with at least 512 bits. It may be generated with `head -c 64 /dev/urandom | base64 --wrap=0`.

Suggest using a placeholder value (eg, `token_key`) enclosed by `@` character (eg, `@tokey_key@`) to avoid writing sensitive data to world readable nix store. Placeholder value will be defined as key in `services.kavita.credentials` and the associated path containing the secret will be replaced at service startup.

**Type:** `string`

**Default:**

```nix
"@token_key@"
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)

## `services.kavita.user`

User account under which Kavita runs.

**Type:** `string`

**Default:**

```nix
"kavita"
```

**Declared in:** [nixos/modules/services/web-apps/kavita.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kavita.nix)
