---
title: "services.code-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.code-server"
license: "MIT"
options: 22
---

# services.code-server

## `services.code-server.enable`

Whether to enable code-server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.package`

The code-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.code-server
```

**Example:**

```nix
pkgs.vscode-with-extensions.override {
  vscode = pkgs.code-server;
  vscodeExtensions = with pkgs.vscode-extensions; [
    bbenoist.nix
    dracula-theme.theme-dracula
  ];
}
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.auth`

The type of authentication to use.

**Type:** `one of "none", "password"`

**Default:**

```nix
"password"
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.disableFileDownloads`

Disable file downloads from Code.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.disableGettingStartedOverride`

Disable the coder/coder override in the Help: Getting Started page.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.disableTelemetry`

Disable telemetry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.disableUpdateCheck`

Disable update check. Without this flag, code-server checks every 6 hours against the latest github release and then notifies you once every week that a new release is available.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.disableWorkspaceTrust`

Disable Workspace Trust feature.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.extensionsDir`

Path to the extensions directory.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.extraArguments`

Additional arguments to pass to code-server.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "--log=info" ]
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.extraEnvironment`

Additional environment variables to pass to code-server.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PKG_CONFIG_PATH = "/run/current-system/sw/lib/pkgconfig";
}
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.extraGroups`

An array of additional groups for the `code-server` user.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "docker"
]
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.extraPackages`

Additional packages to add to the code-server `PATH`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.go ]
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.group`

The group to run code-server under. By default, a group named `code-server` will be created.

**Type:** `string`

**Default:**

```nix
"code-server"
```

**Example:**

```nix
"yourGroup"
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.hashedPassword`

Create the password with: `echo -n 'thisismypassword' | nix run nixpkgs#libargon2 -- "$(head -c 20 /dev/random | base64)" -e`

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.host`

The host name or IP address the server should listen to.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.port`

The port the server should listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4444
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.proxyDomain`

Domain used for proxying ports.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"code-server.lan"
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.socket`

Path to a socket (bind-addr will be ignored).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/code-server/socket"
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.socketMode`

File mode of the socket.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.user`

The user to run code-server as. By default, a user named `code-server` will be created.

**Type:** `string`

**Default:**

```nix
"code-server"
```

**Example:**

```nix
"yourUser"
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)

## `services.code-server.userDataDir`

Path to the user data directory.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/code-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/code-server.nix)
