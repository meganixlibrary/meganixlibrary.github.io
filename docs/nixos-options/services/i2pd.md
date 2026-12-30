---
title: "services.i2pd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.i2pd"
license: "MIT"
options: 27
---

# services.i2pd

## `services.i2pd.enable`

Whether to enable `i2pd` (I2P network router).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.package`

The i2pd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.i2pd
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.autoRestart`

If true, i2pd will be restarted on failure (does not affect clean exit)

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.checkConfig`

Whether to check the configuration at build time by starting i2pd.

i2pd has no parse-only mode, so this check can fail when configured listen addresses are unavailable in the build environment.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels`

Free-form "client" tunnels. Options are passed to `tunnels.conf`. Mnemonic: we connect to someone as a client. See <https://i2pd.readthedocs.io/en/latest/user-guide/tunnels/#client-tunnels>

**Type:** `attribute set of (open submodule of nested (bool, int, string or list of bool, int or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "irc-ilita" = {
    address = "127.0.0.1";
    port = 6668;
    destination = "irc.ilita.i2p";
    destinationport = 6667;
    keys = "irc-keys.dat";
    i2p.streaming.profile = "interactive";
  };
}
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels.<name>.destination`

Remote endpoint, I2P hostname or b32.i2p address

**Type:** `string or (attribute set)`

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels.<name>.i2cp.leaseSetAuthType`

Authentication type for encrypted LeaseSet

**Type:** `null or (signed integer or (one of "DH", "PSK", "none") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels.<name>.i2cp.leaseSetEncType`

List of LeaseSet encryption types

**Type:** `null or (signed integer or (one of "ECIES_MLKEM1024_X25519_AEAD", "ECIES_MLKEM512_X25519_AEAD", "ECIES_MLKEM768_X25519_AEAD", "ECIES_P256_SHA256_AES256CBC", "ECIES_X25519_AEAD", "ELGAMAL") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels.<name>.i2cp.leaseSetType`

Type of LeaseSet to be sent

**Type:** `null or (signed integer or (one of "encrypted", "standard") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels.<name>.i2p.streaming.profile`

Bandwidth usage profile

**Type:** `null or (signed integer or (one of "bulk", "interactive") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels.<name>.port`

Port of client tunnel (on this port i2pd will receive data)

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels.<name>.signaturetype`

Signature type for new keys. `ED25519-SHA512` is default. `RED25519-SHA512` is recommended for encrypted leaseset.

**Type:** `null or (signed integer or (one of "ECDSA-P256", "ECDSA-P384", "ECDSA-P521", "ED25519-SHA512", "GOSTR3410-A-GOSTR3411-256", "GOSTR3410-TC26-A-GOSTR3411-512", "ML-DSA-44", "RED25519-SHA512") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.clientTunnels.<name>.type`

Type of client tunnel. See <https://docs.i2pd.website/en/latest/user-guide/tunnels/#tunnel-types>.

**Type:** `string`

**Default:**

```nix
"client"
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.gracefulShutdown`

If true, i2pd will wait for transit connections to close. Enabling this option **may delay system shutdown/reboot/rebuild-switch up to 10 minutes!**

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.mkSecret`

Deprecated. Use `{ _secret = <path>; }` directly

**Type:** `anything` (read only)

**Default:**

```nix
<function>
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels`

Free-form "server" tunnels. Options are passed to `tunnels.conf`. Mnemonic: we serving some service to others. See <https://i2pd.readthedocs.io/en/latest/user-guide/tunnels/#servergeneric-tunnels>

**Type:** `attribute set of (open submodule of nested (bool, int, string or list of bool, int or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels.<name>.host`

IP address of server (on this address i2pd will send data from I2P)

**Type:** `string or (attribute set)`

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels.<name>.i2cp.leaseSetAuthType`

Authentication type for encrypted LeaseSet

**Type:** `null or (signed integer or (one of "DH", "PSK", "none") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels.<name>.i2cp.leaseSetEncType`

List of LeaseSet encryption types

**Type:** `null or (signed integer or (one of "ECIES_MLKEM1024_X25519_AEAD", "ECIES_MLKEM512_X25519_AEAD", "ECIES_MLKEM768_X25519_AEAD", "ECIES_P256_SHA256_AES256CBC", "ECIES_X25519_AEAD", "ELGAMAL") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels.<name>.i2cp.leaseSetType`

Type of LeaseSet to be sent

**Type:** `null or (signed integer or (one of "encrypted", "standard") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels.<name>.i2p.streaming.profile`

Bandwidth usage profile

**Type:** `null or (signed integer or (one of "bulk", "interactive") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels.<name>.port`

Port of server tunnel (on this port i2pd will send data from I2P)

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels.<name>.signaturetype`

Signature type for new keys. `ED25519-SHA512` is default. `RED25519-SHA512` is recommended for encrypted leaseset.

**Type:** `null or (signed integer or (one of "ECDSA-P256", "ECDSA-P384", "ECDSA-P521", "ED25519-SHA512", "GOSTR3410-A-GOSTR3411-256", "GOSTR3410-TC26-A-GOSTR3411-512", "ML-DSA-44", "RED25519-SHA512") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.serverTunnels.<name>.type`

Type of server tunnel. See <https://docs.i2pd.website/en/latest/user-guide/tunnels/#tunnel-types>.

**Type:** `string`

**Default:**

```nix
"server"
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.settings`

Free-form main i2pd configuration. Options are passed to `i2pd.conf`. See <https://i2pd.readthedocs.io/en/latest/user-guide/configuration/>

Any free-formed option value can be substituted with contents of a provided file by setting it to `{ _secret = <path>; }`. The file is read **at runtime** before i2pd service starts, file permissions are ignored.

**Type:** `open submodule of nested (bool, int, string or list of bool, int or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  meshnets.yggdrasil = true; # Enable yggdrasil network support

  port = {
    _secret = "/run/secrets/i2pd-port";
    _secretPlaceholder = 0; # An optional placeholder value used when checking configuration
  };
}
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.settings.bandwidth`

Set a router bandwidth limit: integer in KBps or alias. Note that integer bandwidth will be rounded. If not set, i2pd defaults to `32KBps`.

**Type:** `null or ((positive integer, meaning >0, or one of "L", "O", "P", "X") or (one of "2048KBps", "256KBps", "32KBps", "UNLIMITED") convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)

## `services.i2pd.settings.loglevel`

The log level

**Type:** `one of "debug", "info", "warn", "error", "critical", "none"`

**Default:**

```nix
"error"
```

**Declared in:** [nixos/modules/services/networking/i2pd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/i2pd.nix)
