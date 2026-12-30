---
title: "services.tor.settings"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tor.settings"
license: "MIT"
options: 141
part_of: "services/tor.md"
---

# services.tor.settings

**Parts of this page:**

- [services.tor.settings.HidServAuth](settings/HidServAuth.md): 3 options

## `services.tor.settings`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en) for documentation.

**Type:** `open submodule of settings option`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AccountingMax`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AccountingMax).

**Type:** `null or signed integer or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AccountingStart`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AccountingStart).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.Address`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#Address).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AssumeReachable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AssumeReachable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AuthDirHasIPv6Connectivity`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AuthDirHasIPv6Connectivity).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AuthDirListBadExits`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AuthDirListBadExits).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AuthDirPinKeys`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AuthDirPinKeys).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AuthDirSharedRandomness`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AuthDirSharedRandomness).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AuthDirTestEd25519LinkKeys`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AuthDirTestEd25519LinkKeys).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AuthoritativeDirectory`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AuthoritativeDirectory).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AutomapHostsOnResolve`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AutomapHostsOnResolve).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.AutomapHostsSuffixes`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#AutomapHostsSuffixes).

**Type:** `list of string`

**Default:**

```nix
[
  ".onion"
  ".exit"
]
```

**Example:**

```nix
[
  ".onion"
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.BandwidthBurst`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#BandwidthBurst).

**Type:** `null or signed integer or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.BandwidthRate`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#BandwidthRate).

**Type:** `null or signed integer or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.BridgeAuthoritativeDir`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#BridgeAuthoritativeDir).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.BridgeRecordUsageByCountry`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#BridgeRecordUsageByCountry).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.BridgeRelay`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#BridgeRelay).

**Type:** `null or boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.CacheDirectory`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#CacheDirectory).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.CacheDirectoryGroupReadable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#CacheDirectoryGroupReadable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.CellStatistics`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#CellStatistics).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ClientAutoIPv6ORPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ClientAutoIPv6ORPort).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ClientDNSRejectInternalAddresses`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ClientDNSRejectInternalAddresses).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ClientOnionAuthDir`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ClientOnionAuthDir).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ClientPreferIPv6DirPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ClientPreferIPv6DirPort).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ClientPreferIPv6ORPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ClientPreferIPv6ORPort).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ClientRejectInternalAddresses`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ClientRejectInternalAddresses).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ClientUseIPv4`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ClientUseIPv4).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ClientUseIPv6`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ClientUseIPv6).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ConnDirectionStatistics`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ConnDirectionStatistics).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ConstrainedSockets`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ConstrainedSockets).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ContactInfo`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ContactInfo).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ControlPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ControlPort).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    port = 9051;
  }
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ControlPortFileGroupReadable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ControlPortFileGroupReadable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ControlPortWriteToFile`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ControlPortWriteToFile).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ControlSocket`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ControlSocket).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ControlSocketsGroupWritable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ControlSocketsGroupWritable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.CookieAuthFile`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#CookieAuthFile).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.CookieAuthFileGroupReadable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#CookieAuthFileGroupReadable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.CookieAuthentication`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#CookieAuthentication).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DNSPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DNSPort).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule) or list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DataDirectory`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DataDirectory).

**Type:** `null or absolute path`

**Default:**

```nix
"/var/lib/tor"
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DataDirectoryGroupReadable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DataDirectoryGroupReadable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DirAllowPrivateAddresses`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DirAllowPrivateAddresses).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DirCache`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DirCache).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DirPolicy`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DirPolicy).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "accept *:*"
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DirPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DirPort).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
443
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DirPortFrontPage`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DirPortFrontPage).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DirReqStatistics`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DirReqStatistics).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DisableAllSwap`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DisableAllSwap).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DisableDebuggerAttachment`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DisableDebuggerAttachment).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DisableNetwork`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DisableNetwork).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DisableOOSCheck`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DisableOOSCheck).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DoSCircuitCreationEnabled`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DoSCircuitCreationEnabled).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DoSConnectionEnabled`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DoSConnectionEnabled).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DoSRefuseSingleHopClientRendezvous`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DoSRefuseSingleHopClientRendezvous).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DormantCanceledByStartup`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DormantCanceledByStartup).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DormantOnFirstStartup`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DormantOnFirstStartup).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DormantTimeoutDisabledByIdleStreams`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DormantTimeoutDisabledByIdleStreams).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.DownloadExtraInfo`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#DownloadExtraInfo).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.EnforceDistinctSubnets`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#EnforceDistinctSubnets).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.EntryStatistics`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#EntryStatistics).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExitPolicy`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExitPolicy).

**Type:** `list of string`

**Default:**

```nix
[
  "reject *:*"
]
```

**Example:**

```nix
[
  "accept *:*"
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExitPolicyRejectLocalInterfaces`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExitPolicyRejectLocalInterfaces).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExitPolicyRejectPrivate`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExitPolicyRejectPrivate).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExitPortStatistics`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExitPortStatistics).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExitRelay`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExitRelay).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExtORPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExtORPort).

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExtORPortCookieAuthFile`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExtORPortCookieAuthFile).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExtORPortCookieAuthFileGroupReadable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExtORPortCookieAuthFileGroupReadable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExtendAllowPrivateAddresses`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExtendAllowPrivateAddresses).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ExtraInfoStatistics`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ExtraInfoStatistics).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.FascistFirewall`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#FascistFirewall).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.FetchDirInfoEarly`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#FetchDirInfoEarly).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.FetchDirInfoExtraEarly`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#FetchDirInfoExtraEarly).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.FetchHidServDescriptors`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#FetchHidServDescriptors).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.FetchServerDescriptors`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#FetchServerDescriptors).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.FetchUselessDescriptors`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#FetchUselessDescriptors).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.GeoIPFile`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#GeoIPFile).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.GeoIPv6File`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#GeoIPv6File).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.GuardfractionFile`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#GuardfractionFile).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.HSLayer2Nodes`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HSLayer2Nodes).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.HSLayer3Nodes`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HSLayer3Nodes).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.HTTPTunnelPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HTTPTunnelPort).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule) or list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.HiddenServiceNonAnonymousMode`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceNonAnonymousMode).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.HiddenServiceStatistics`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceStatistics).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.IPv6Exit`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#IPv6Exit).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.KeyDirectory`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#KeyDirectory).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.KeyDirectoryGroupReadable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#KeyDirectoryGroupReadable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.LogMessageDomains`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#LogMessageDomains).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.LongLivedPorts`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#LongLivedPorts).

**Type:** `list of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.MainloopStats`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#MainloopStats).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.MaxAdvertisedBandwidth`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#MaxAdvertisedBandwidth).

**Type:** `null or signed integer or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.MaxCircuitDirtiness`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#MaxCircuitDirtiness).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.MaxClientCircuitsPending`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#MaxClientCircuitsPending).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.NATDPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#NATDPort).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule) or list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.NewCircuitPeriod`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#NewCircuitPeriod).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.Nickname`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#Nickname).

**Type:** `null or string matching the pattern ^[a-zA-Z0-9]{1,19}$`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ORPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ORPort).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
443
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.OfflineMasterKey`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#OfflineMasterKey).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.OptimisticData`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#OptimisticData).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.PaddingStatistics`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#PaddingStatistics).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.PerConnBWBurst`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#PerConnBWBurst).

**Type:** `null or signed integer or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.PerConnBWRate`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#PerConnBWRate).

**Type:** `null or signed integer or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.PidFile`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#PidFile).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ProtocolWarnings`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ProtocolWarnings).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.PublishHidServDescriptors`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#PublishHidServDescriptors).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.PublishServerDescriptor`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#PublishServerDescriptor).

**Type:** `null or one of false, true, 0, 1, "0", "1", "v3", "bridge"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ReachableAddresses`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ReachableAddresses).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ReachableDirAddresses`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ReachableDirAddresses).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ReachableORAddresses`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ReachableORAddresses).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ReducedExitPolicy`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ReducedExitPolicy).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.RefuseUnknownExits`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#RefuseUnknownExits).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.RejectPlaintextPorts`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#RejectPlaintextPorts).

**Type:** `list of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.RelayBandwidthBurst`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#RelayBandwidthBurst).

**Type:** `null or signed integer or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.RelayBandwidthRate`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#RelayBandwidthRate).

**Type:** `null or signed integer or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.SOCKSPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#SOCKSPort).

**Type:** `list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule))`

**Default:**

```nix
if config.services.tor.settings.HiddenServiceNonAnonymousMode == true
then [ { port = 0; } ]
else [ ]
```

**Example:**

```nix
[
  {
    port = 9090;
  }
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.Sandbox`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#Sandbox).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerDNSAllowBrokenConfig`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ServerDNSAllowBrokenConfig).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerDNSAllowNonRFC953Hostnames`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ServerDNSAllowNonRFC953Hostnames).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerDNSDetectHijacking`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ServerDNSDetectHijacking).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerDNSRandomizeCase`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ServerDNSRandomizeCase).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerDNSResolvConfFile`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ServerDNSResolvConfFile).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerDNSSearchDomains`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ServerDNSSearchDomains).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerTransportPlugin`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ServerTransportPlugin).

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerTransportPlugin.exec`

Command of pluggable transport.

**Type:** `string`

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ServerTransportPlugin.transports`

List of pluggable transports.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "obfs2"
  "obfs3"
  "obfs4"
  "scramblesuit"
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.ShutdownWaitLength`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#ShutdownWaitLength).

**Type:** `signed integer`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.SocksPolicy`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#SocksPolicy).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "accept *:*"
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.TestingTorNetwork`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#TestingTorNetwork).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.TransPort`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#TransPort).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule) or list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or value "auto" (singular enum) or (submodule))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.TransProxyType`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#TransProxyType).

**Type:** `null or one of "default", "TPROXY", "ipfw", "pf-divert"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.UnixSocksGroupWritable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#UnixSocksGroupWritable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.UseDefaultFallbackDirs`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#UseDefaultFallbackDirs).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.UseMicrodescriptors`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#UseMicrodescriptors).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.V3AuthUseLegacyKey`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#V3AuthUseLegacyKey).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.V3AuthoritativeDirectory`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#V3AuthoritativeDirectory).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.VersioningAuthoritativeDirectory`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#VersioningAuthoritativeDirectory).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.VirtualAddrNetworkIPv4`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#VirtualAddrNetworkIPv4).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.VirtualAddrNetworkIPv6`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#VirtualAddrNetworkIPv6).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.settings.WarnPlaintextPorts`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#WarnPlaintextPorts).

**Type:** `list of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)
