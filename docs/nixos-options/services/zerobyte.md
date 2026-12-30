---
title: "services.zerobyte"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zerobyte"
license: "MIT"
options: 11
---

# services.zerobyte

## `services.zerobyte.enable`

Whether to enable Zerobyte, backup automation for self-hosters built on top of restic.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.package`

The zerobyte package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zerobyte
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.appSecretFile`

Path to a file containing the application secret (32–256 characters), used to encrypt sensitive data in the database. Generate one with `openssl rand -hex 32`.

This should not be a path in the Nix store. The file is passed to the service via systemd credentials.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/zerobyte-app-secret"
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.dataDir`

Directory used to store the database, encryption keys, local repositories, volume mounts and the restic cache.

Do not point this to a network share, this will cause permission issues and strong performance degradation.

**Type:** `string`

**Default:**

```nix
"/var/lib/zerobyte"
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.environmentFile`

Environment file loaded by systemd, which may be used to pass secrets such as `APP_SECRET` to Zerobyte without putting them into the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/zerobyte.env"
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.extraPackages`

Extra packages added to the `PATH` of the Zerobyte service. The default contains the tools needed to mount NFS, SMB, WebDAV and SFTP volumes. Add `shoutrrr` here if you want notifications to be delivered.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [ cifs-utils davfs2 fuse3 nfs-utils openssh sshfs util-linux ]
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.group`

Group under which Zerobyte runs.

**Type:** `string`

**Default:**

```nix
"zerobyte"
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.openFirewall`

Whether to open the firewall for the Zerobyte web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.provisioningFile`

Path to a JSON file with operator-managed repositories and volumes to sync at startup. See <https://zerobyte.app/docs/guides/provisioning> for the format.

This may contain secrets, so it should not be a path in the Nix store. The file is passed to the service via systemd credentials.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.settings`

Zerobyte configuration passed as environment variables. See <https://github.com/nicotsx/zerobyte#configuration> for the available settings.

`BASE_URL` is required. It is highly discouraged to expose Zerobyte directly to the internet; bind `HOST` to localhost and use a secure tunnel or an authenticating reverse proxy instead.

Do not put secrets here; use [`services.zerobyte.environmentFile`](#serviceszerobyteenvironmentfile) instead.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BASE_URL = "https://zerobyte.example.com";
  GOMAXPROCS = 2;
  LOG_LEVEL = "debug";
  TRUST_PROXY = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)

## `services.zerobyte.user`

User account under which Zerobyte runs.

**Type:** `string`

**Default:**

```nix
"zerobyte"
```

**Declared in:** [nixos/modules/services/web-apps/zerobyte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zerobyte.nix)
