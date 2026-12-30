---
title: "networking.wireless"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.wireless"
license: "MIT"
options: 29
---

# networking.wireless

## `networking.wireless.enable`

Whether to enable wpa_supplicant.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.enableHardening`

Whether to apply security hardening measures to wpa_supplicant. These include limiting access to the filesystem, devices and network capabilities.

> **Note:** Disabling this will increase the potential attack surface if the wpa_supplicant daemon becomes compromised, but it may be necessary for more complex enterprise networks (for example requiring access to mutable files, smart cards or TPM devices).

**Type:** `unspecified value`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.allowAuxiliaryImperativeNetworks`

Whether to allow configuring networks "imperatively" (e.g. via `wpa_supplicant_gui`) and declaratively via [`networking.wireless.networks`](#networkingwirelessnetworks).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.athUserRegulatoryDomain`

If enabled, sets the ATH_USER_REGD kernel config switch to true to disable the enforcement of EEPROM regulatory restrictions for ath drivers. Requires at least Linux 5.8.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/network/ath-user-regd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/network/ath-user-regd.nix)

## `networking.wireless.autoDetectInterfaces`

Whether to enable automatic detection of wireless interfaces.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.dbusControlled`

Whether to enable the DBus control interface. This is only needed when using NetworkManager or connman.

**Type:** `boolean`

**Default:**

```nix
length config.networking.wireless.interfaces < 2
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.driver`

Force a specific wpa_supplicant driver.

**Type:** `string`

**Default:**

```nix
"nl80211,wext"
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.extraConfig`

Extra lines appended to the configuration file. See `wpa_supplicant.conf(5)` for available options.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  p2p_disabled=1
''
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.extraConfigFiles`

Extra wpa_supplicant configuration files to load.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.fallbackToWPA2`

Whether to fall back to WPA2 authentication protocols if WPA3 failed. This allows old wireless cards (that lack recent features required by WPA3) to connect to mixed WPA2/WPA3 access points.

To avoid possible downgrade attacks, disable this options.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.interfaces`

The interfaces `wpa_supplicant` will use. If empty and [`networking.wireless.autoDetectInterfaces`](#networkingwirelessautodetectinterfaces) is true it will automatically use all wireless interfaces.

> **Note:** A separate wpa_supplicant instance will be started for each interface.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "wlan0"
  "wlan1"
]
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.iwd.enable`

Whether to enable iwd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/iwd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iwd.nix)

## `networking.wireless.iwd.package`

The iwd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.iwd
```

**Declared in:** [nixos/modules/services/networking/iwd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iwd.nix)

## `networking.wireless.iwd.settings`

Options passed to iwd. See `iwd.config(5)` for supported options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Network = {
    EnableIPv6 = true;
    RoutePriorityOffset = 300;
  };
  Settings = {
    AutoConnect = true;
  };
}
```

**Declared in:** [nixos/modules/services/networking/iwd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iwd.nix)

## `networking.wireless.networks`

The network definitions to automatically connect to when `wpa_supplicant` is running. If this parameter is left empty wpa_supplicant will use /etc/wpa_supplicant.conf as the configuration file.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ echelon = {                   # SSID with no spaces or special characters
    psk = "abcdefgh";           # (password will be written to /nix/store!)
  };

  echelon = {                   # safe version of the above: read PSK from the
    pskRaw = "ext:psk_echelon"; # variable psk_echelon, defined in secretsFile,
  };                            # this won't leak into /nix/store

  "echelon's AP" = {            # SSID with spaces and/or special characters
     psk = "ijklmnop";          # (password will be written to /nix/store!)
  };

  "free.wifi" = {};             # Public wireless network
}
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.auth`

Use this option to configure advanced authentication methods like EAP. See `wpa_supplicant.conf(5)` for example configurations.

> **Warning:** Be aware that this will be written to the Nix store in plaintext! Use an external reference like `ext:secretname` for secrets.

> **Note:** Mutually exclusive with `psk` and `pskRaw`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
''
  eap=PEAP
  identity="user@example.com"
  password=ext:example_password
''
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.authProtocols`

The list of authentication protocols accepted by this network. This corresponds to the `key_mgmt` option in wpa_supplicant.

**Type:** `list of (one of "WPA-PSK", "WPA-EAP", "IEEE8021X", "NONE", "WPA-NONE", "FT-PSK", "FT-EAP", "FT-EAP-SHA384", "WPA-PSK-SHA256", "WPA-EAP-SHA256", "SAE", "FT-SAE", "WPA-EAP-SUITE-B", "WPA-EAP-SUITE-B-192", "OSEN", "FILS-SHA256", "FILS-SHA384", "FT-FILS-SHA256", "FT-FILS-SHA384", "OWE", "DPP")`

**Default:**

```nix
[
  "WPA-PSK"
  "WPA-EAP"
  "SAE"
  "FT-PSK"
  "FT-EAP"
  "FT-SAE"
]
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.bssid`

If set, this network block is used only when associating with the AP using the configured BSSID.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"02:00:00:00:00:01"
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.extraConfig`

Extra configuration lines appended to the network block. See `wpa_supplicant.conf(5)` for available options.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
''
  bssid_blacklist=02:11:22:33:44:55 02:22:aa:44:55:66
''
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.hidden`

Set this to `true` if the SSID of the network is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
{ echelon = {
    hidden = true;
    psk = "abcdefgh";
  };
}
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.priority`

By default, all networks will get same priority group (0). If some of the networks are more desirable, this field can be used to change the order in which wpa_supplicant goes through the networks when selecting a BSS. The priority groups will be iterated in decreasing priority (i.e., the larger the priority value, the sooner the network is matched against the scan results). Within each priority group, networks will be selected based on security policy, signal strength, etc.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.psk`

The network's pre-shared key in plaintext defaulting to being a network without any authentication.

> **Warning:** Be aware that this will be written to the Nix store in plaintext! Use `pskRaw` with an external reference to keep it safe.

> **Note:** Mutually exclusive with `pskRaw`.

**Type:** `null or string matching the pattern [[:print:]]{8,63}`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.pskRaw`

Either the raw pre-shared key in hexadecimal format or the name of the secret (as defined inside [`networking.wireless.secretsFile`](#networkingwirelesssecretsfile) and prefixed with `ext:`) containing the network pre-shared key.

> **Warning:** Be aware that this will be written to the Nix store in plaintext! Always use an external reference.

> **Note:** The external secret can be either the plaintext passphrase or the raw pre-shared key.

> **Note:** Mutually exclusive with `psk` and `auth`.

**Type:** `null or string matching the pattern ([[:xdigit:]]{64})|(ext:[^=]+)`

**Default:**

```nix
null
```

**Example:**

```nix
"ext:name_of_the_secret_here"
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.networks.<name>.ssid`

You could use this field to override the network's ssid. This can be useful to, for example, specify two networks that share the same SSID but not the same password. Specifying the BSSID of the network can make two entries of the same SSID show up as different ones in wpa_cli.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.pkcs11.enable`

Whether to make the OpenSSL pkcs11 engine available to wpa_supplicant, for EAP-TLS authentication with client keys on PKCS#11 tokens such as smartcards or a TPM.

> **Note:** With [`networking.wireless.enableHardening`](#networkingwirelessenablehardening) enabled, the service is additionally granted:
>
> - Membership in [`security.tpm2.tssGroup`](../security/tpm2.md#securitytpm2tssgroup).
> - Access to the TPM device configured by [`security.tpm2.tctiEnvironment.deviceConf`](../security/tpm2.md#securitytpm2tctienvironmentdeviceconf).
> - pcscd socket for smartcard readers.
> - Access to default system-wide token store `/etc/tpm2_pkcs11`. Note that the hardened service by default has no home directory, so only the system store location applies.
>
> The store must be writable by [`security.tpm2.tssGroup`](../security/tpm2.md#securitytpm2tssgroup). Enable [`security.tpm2.pkcs11.enable`](../security/tpm2.md#securitytpm2pkcs11enable) option to grant tss group access to the store.

> **Note:** wpa_supplicant loads the engine through OpenSSL's dynamic engine mechanism, which only searches OpenSSL's own store path; This option points the search path (the `OPENSSL_ENGINES` environment variable) at the configured libp11 package instead, which shadows OpenSSL's built-in engine directory rather than extending it.
>
> wpa_supplicant never requests the engines shipped there (afalg, capi, loader_attic, padlock), so this is normally invisible. A configuration that nevertheless loads one of them by name inside this service (e.g. through a custom `OPENSSL_CONF`) can restore the union of both directories:
>
> ```nix
> networking.wireless.pkcs11.package = pkgs.symlinkJoin {
>   name = "wpa-supplicant-engines";
>   paths = [ pkgs.libp11 ];
>   postBuild = "ln -s ${pkgs.openssl.out}/lib/engines-3/*.so $out/lib/engines/";
> };
> ```

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.pkcs11.package`

The libp11 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libp11
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.scanOnLowSignal`

Whether to periodically scan for (better) networks when the signal of the current one is low. This will make roaming between access points faster, but will consume more power.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.secretsFile`

File consisting of lines of the form `varname=value` to define variables for the wireless configuration.

Secrets (PSKs, passwords, etc.) can be provided without adding them to the world-readable Nix store by defining them in the secrets file and referring to them in option [`networking.wireless.networks`](#networkingwirelessnetworks) with the syntax `ext:secretname`. Example:

```
# content of /run/secrets/wireless.conf
psk_home=mypassword
psk_other=6a381cea59c7a2d6b30736ba0e6f397f7564a044bcdb7a327a1d16a1ed91b327
pass_work=myworkpassword

# wireless-related configuration
networking.wireless.secretsFile = "/run/secrets/wireless.conf";
networking.wireless.networks = {
  home.pskRaw = "ext:psk_home";
  other.pskRaw = "ext:psk_other";
  work.auth = ''
    eap=PEAP
    identity="my-user@example.com"
    password=ext:pass_work
  '';
};
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/wireless.conf"
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)

## `networking.wireless.userControlled`

Allow users of the `wpa_supplicant` group to control wpa_supplicant through wpa_gui or wpa_cli. This is useful for laptop users that switch networks a lot and don't want to depend on a large package such as NetworkManager just to pick nearby access points.

> **Note:** When networks are configured declaratively, you cannot persist any settings via wpa_gui or wpa_cli, unless `allowAuxiliaryImperativeNetworks` is used.

**Type:** `boolean or (attribute set) convertible to it`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/wpa_supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wpa_supplicant.nix)
