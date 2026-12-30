---
title: "networking.openconnect"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.openconnect"
license: "MIT"
options: 10
---

# networking.openconnect

## `networking.openconnect.package`

The openconnect package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openconnect
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces`

OpenConnect interfaces.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  openconnect0 = {
    gateway = "gateway.example.com";
    passwordFile = "/var/lib/secrets/openconnect-passwd";
    protocol = "anyconnect";
    user = "example-user";
  };
}
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces.<name>.autoStart`

Whether this VPN connection should be started automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces.<name>.certificate`

Certificate to authenticate with.

**Type:** `null or absolute path or PKCS#11 URI`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/openconnect_certificate.pem"
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces.<name>.extraOptions`

Extra config to be appended to the interface config. It should contain long-format options as would be accepted on the command line by `openconnect` (see <https://www.infradead.org/openconnect/manual.html>). Non-key-value options like `deflate` can be used by declaring them as booleans, i. e. `deflate = true;`.

**Type:** `attribute set of (string or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  compression = "stateless";
  no-dtls = true;
  no-http-keepalive = true;
}
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces.<name>.gateway`

Gateway server to connect to.

**Type:** `string`

**Example:**

```nix
"gateway.example.com"
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces.<name>.passwordFile`

File containing the password to authenticate with. This is passed to `openconnect` via the `--passwd-on-stdin` option.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/openconnect-passwd"
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces.<name>.privateKey`

Private key to authenticate with.

**Type:** `null or absolute path or PKCS#11 URI`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/openconnect_private_key.pem"
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces.<name>.protocol`

Protocol to use.

**Type:** `one of "anyconnect", "array", "nc", "pulse", "gp", "f5", "fortinet"`

**Example:**

```nix
"anyconnect"
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)

## `networking.openconnect.interfaces.<name>.user`

Username to authenticate with.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example-user"
```

**Declared in:** [nixos/modules/services/networking/openconnect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/openconnect.nix)
