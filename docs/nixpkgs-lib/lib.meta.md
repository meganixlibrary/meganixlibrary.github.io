---
title: "lib.meta"
source: "nixpkgs-lib"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-functions-library-meta"
license: "MIT"
---

# lib.meta

functions for derivation metadata

## `lib.meta.addMetaAttrs`

Add to or override the meta attributes of the given derivation.

### Inputs

- `newAttrs`

  1\. Function argument

- `drv`

  2\. Function argument

### Type

```
addMetaAttrs :: AttrSet -> Derivation -> Derivation
```

### Examples

**Example 273. `lib.meta.addMetaAttrs` usage example**

```nix
addMetaAttrs {description = "Bla blah";} somePkg
```

Located at [lib/meta.nix:56](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L56) in `<nixpkgs>`.

## `lib.meta.appendToName`

Append a suffix to the name of a package (before the version part).

### Inputs

- `suffix`

  1\. Function argument

### Type

```
appendToName :: String -> Derivation -> Derivation
```

Located at [lib/meta.nix:154](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L154) in `<nixpkgs>`.

## `lib.meta.availableOn`

Check if a package is available on a given platform.

A package is available on a platform if both

1.  One of `meta.platforms` pattern matches the given platform, or `meta.platforms` is not present.

2.  None of `meta.badPlatforms` pattern matches the given platform.

### Inputs

- `platform`

  1\. Function argument

- `pkg`

  2\. Function argument

### Examples

**Example 274. `lib.meta.availableOn` usage example**

```nix
lib.meta.availableOn { system = "aarch64-darwin"; } pkg.zsh
=> true
```

Located at [lib/meta.nix:366](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L366) in `<nixpkgs>`.

## `lib.meta.cpeFullVersionWithVendor`

Generate [CPE parts](../nixpkgs-manual/stdenv/meta.md#metaidentifierscpeparts) from inputs. Copies `vendor` and `version` to the output, and sets `update` to `*`.

### Inputs

- `vendor`

  package's vendor

- `version`

  package's version

### Type

```
cpeFullVersionWithVendor :: String -> String -> { update :: String; vendor :: String; version :: String; }
```

### Examples

**Example 275. `lib.meta.cpeFullVersionWithVendor` usage example**

```nix
lib.meta.cpeFullVersionWithVendor "gnu" "1.2.3"
=> {
  vendor = "gnu";
  version = "1.2.3";
  update = "*";
}
```

**Example 276. `lib.meta.cpeFullVersionWithVendor` usage in derivations**

```nix
mkDerivation rec {
  version = "1.2.3";
  # ...
  meta = {
    # ...
    identifiers.cpeParts = lib.meta.cpeFullVersionWithVendor "gnu" version;
  };
}
```

Located at [lib/meta.nix:716](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L716) in `<nixpkgs>`.

## `lib.meta.defaultPriority`

The default priority of packages in Nix. See `defaultPriority` in [`src/nix/profile.cc`](https://github.com/NixOS/nix/blob/master/src/nix/profile.cc#L47).

Located at [lib/meta.nix:189](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L189) in `<nixpkgs>`.

## `lib.meta.dontDistribute`

Disable Hydra builds of given derivation.

### Inputs

- `drv`

  1\. Function argument

### Type

```
dontDistribute :: Derivation -> Derivation
```

Located at [lib/meta.nix:80](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L80) in `<nixpkgs>`.

## `lib.meta.getDarwinApp`

Get the path to the main darwin app of a package based on `meta.mainDarwinApp`

### Inputs

- `x`

  1\. Function argument

### Type

```
getDarwinApp :: Derivation -> StorePath
```

### Examples

**Example 277. `lib.meta.getDarwinApp` usage example**

```nix
getDarwinApp pkgs.vscodium
=> "/nix/store/0y95mgmlrs8cayv2cnj23xjfljwhlib0-vscodium-1.121.03429/Applications/VSCodium.app"
getDarwinApp pkgs.slack
=> "/nix/store/g52cl8dblki8dr5bkr0vajpkralkmhi0-slack-4.49.89/Applications/Slack.app"
```

Located at [lib/meta.nix:612](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L612) in `<nixpkgs>`.

## `lib.meta.getDarwinApp'`

Get the path of an darwin app for a derivation.

### Inputs

- `x`

  1\. Function argument

- `y`

  2\. Function argument

### Type

```
getDarwinApp' :: Derivation -> String -> StorePath
```

### Examples

**Example 278. `lib.meta.getDarwinApp'` usage example**

```nix
getDarwinApp' pkgs.linear "Linear.app"
=> "/nix/store/z4vh6ldb2vpspv307q7mk6wazfmh5dic-linear-1.30.2/Applications/Linear.app"
getDarwinApp' pkgs.vscodium "VSCodium.app"
=> "/nix/store/0y95mgmlrs8cayv2cnj23xjfljwhlib0-vscodium-1.121.03429/Applications/VSCodium.app"
```

Located at [lib/meta.nix:652](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L652) in `<nixpkgs>`.

## `lib.meta.getExe`

Get the path to the main program of a package based on `meta.mainProgram`

### Inputs

- `x`

  1\. Function argument

### Type

```
getExe :: Derivation -> StorePath
```

### Examples

**Example 279. `lib.meta.getExe` usage example**

```nix
getExe pkgs.hello
=> "/nix/store/g124820p9hlv4lj8qplzxw1c44dxaw1k-hello-2.12/bin/hello"
getExe pkgs.mustache-go
=> "/nix/store/am9ml4f4ywvivxnkiaqwr0hyxka1xjsf-mustache-go-1.3.0/bin/mustache"
```

Located at [lib/meta.nix:525](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L525) in `<nixpkgs>`.

## `lib.meta.getExe'`

Get the path of a program of a derivation.

### Inputs

- `x`

  1\. Function argument

- `y`

  2\. Function argument

### Type

```
getExe' :: Derivation -> String -> StorePath
```

### Examples

**Example 280. `lib.meta.getExe'` usage example**

```nix
getExe' pkgs.hello "hello"
=> "/nix/store/g124820p9hlv4lj8qplzxw1c44dxaw1k-hello-2.12/bin/hello"
getExe' pkgs.imagemagick "convert"
=> "/nix/store/5rs48jamq7k6sal98ymj9l4k2bnwq515-imagemagick-7.1.1-15/bin/convert"
```

Located at [lib/meta.nix:571](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L571) in `<nixpkgs>`.

## `lib.meta.getLicenseFromSpdxId`

Get the corresponding attribute in lib.licenses from the SPDX ID or warn and fallback to `{ shortName = <license string>; }`.

For SPDX IDs, see https://spdx.org/licenses. Note that some SPDX licenses might be missing.

### Type

```
getLicenseFromSpdxId :: String -> {
  deprecated :: Bool;
  free :: Bool;
  fullName :: String;
  redistributable :: Bool;
  shortName :: String;
  spdxId :: String;
  url :: String;
}
```

### Examples

**Example 281. `lib.meta.getLicenseFromSpdxId` usage example**

```nix
lib.getLicenseFromSpdxId "MIT" == lib.licenses.mit
=> true
lib.getLicenseFromSpdxId "mIt" == lib.licenses.mit
=> true
lib.getLicenseFromSpdxId "MY LICENSE"
=> trace: warning: getLicenseFromSpdxId: No license matches the given SPDX ID: MY LICENSE
=> { shortName = "MY LICENSE"; }
```

Located at [lib/meta.nix:432](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L432) in `<nixpkgs>`.

## `lib.meta.getLicenseFromSpdxIdOr`

Get the corresponding attribute in lib.licenses from the SPDX ID or fallback to the given default value.

For SPDX IDs, see https://spdx.org/licenses. Note that some SPDX licenses might be missing.

### Inputs

- `licstr`

  1\. SPDX ID string to find a matching license

- `default`

  2\. Fallback value when a match is not found

### Type

```
getLicenseFromSpdxIdOr :: String -> a -> ({
  deprecated :: Bool;
  free :: Bool;
  fullName :: String;
  redistributable :: Bool;
  shortName :: String;
  spdxId :: String;
  url :: String;
} | a)
```

### Examples

**Example 282. `lib.meta.getLicenseFromSpdxIdOr` usage example**

```nix
lib.getLicenseFromSpdxIdOr "MIT" null == lib.licenses.mit
=> true
lib.getLicenseFromSpdxId "mIt" null == lib.licenses.mit
=> true
lib.getLicenseFromSpdxIdOr "MY LICENSE" lib.licenses.free == lib.licenses.free
=> true
lib.getLicenseFromSpdxIdOr "MY LICENSE" null
=> null
lib.getLicenseFromSpdxIdOr "MY LICENSE" (throw "No SPDX ID matches MY LICENSE")
=> error: No SPDX ID matches MY LICENSE
```

Located at [lib/meta.nix:488](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L488) in `<nixpkgs>`.

## `lib.meta.hiPrio`

Increase the nix-env priority of the package, i.e., this version/variant of the package will be preferred.

### Inputs

- `drv`

  1\. Function argument

### Type

```
hiPrio :: Derivation -> Derivation
```

Located at [lib/meta.nix:261](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L261) in `<nixpkgs>`.

## `lib.meta.hiPrioSet`

Apply `hiPrio` to an attrset with derivations.

### Inputs

- `set`

  1\. Function argument

### Type

```
hiPrioSet :: { [String] :: Derivation } -> { [String] :: Derivation }
```

Located at [lib/meta.nix:278](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L278) in `<nixpkgs>`.

## `lib.meta.licensesSpdx`

Mapping of SPDX ID to the attributes in lib.licenses.

For SPDX IDs, see https://spdx.org/licenses. Note that some SPDX licenses might be missing.

### Examples

**Example 283. `lib.meta.licensesSpdx` usage example**

```nix
lib.licensesSpdx.MIT == lib.licenses.mit
=> true
lib.licensesSpdx."MY LICENSE"
=> error: attribute 'MY LICENSE' missing
```

Located at [lib/meta.nix:390](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L390) in `<nixpkgs>`.

## `lib.meta.lowPrio`

Decrease the nix-env priority of the package, i.e., other versions/variants of the package will be preferred.

### Inputs

- `drv`

  1\. Function argument

### Type

```
lowPrio :: Derivation -> Derivation
```

Located at [lib/meta.nix:226](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L226) in `<nixpkgs>`.

## `lib.meta.lowPrioSet`

Apply `lowPrio` to an attrset with derivations.

### Inputs

- `set`

  1\. Function argument

### Type

```
lowPrioSet :: { [String] :: Derivation } -> { [String] :: Derivation }
```

Located at [lib/meta.nix:243](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L243) in `<nixpkgs>`.

## `lib.meta.mapDerivationAttrset`

Apply a function to each derivation and only to derivations in an attrset.

### Inputs

- `f`

  1\. Function argument

- `set`

  2\. Function argument

### Type

```
mapDerivationAttrset :: (Derivation -> a) -> AttrSet -> AttrSet
```

Located at [lib/meta.nix:183](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L183) in `<nixpkgs>`.

## `lib.meta.platformMatch`

Check to see if a platform is matched by the given `meta.platforms` element.

A `meta.platform` pattern is either

1.  (legacy) a system string.

2.  (modern) a pattern for the entire platform structure (see `lib.systems.inspect.platformPatterns`).

3.  (modern) a pattern for the platform `parsed` field (see `lib.systems.inspect.patterns`).

We can inject these into a pattern for the whole of a structured platform, and then match that.

### Inputs

- `platform`

  1\. Function argument

- `elem`

  2\. Function argument

### Examples

**Example 284. `lib.meta.platformMatch` usage example**

```nix
lib.meta.platformMatch { system = "aarch64-darwin"; } "aarch64-darwin"
=> true
```

Located at [lib/meta.nix:316](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L316) in `<nixpkgs>`.

## `lib.meta.setName`

Change the [symbolic name of a derivation](https://nixos.org/manual/nix/stable/language/derivations.html#attr-name).

> **Warning:** Dependent derivations will be rebuilt when the symbolic name is changed.

### Inputs

- `name`

  1\. Function argument

- `drv`

  2\. Function argument

### Type

```
setName :: String -> Derivation -> Derivation
```

Located at [lib/meta.nix:105](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L105) in `<nixpkgs>`.

## `lib.meta.setPrio`

Set the nix-env priority of the package. Note that higher values are lower priority, and vice versa.

### Inputs

- `priority`

  1\. The priority to set.

- `drv`

  2\. Function argument

### Type

```
setPrio :: Int -> Derivation -> Derivation
```

Located at [lib/meta.nix:208](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L208) in `<nixpkgs>`.

## `lib.meta.updateName`

Like `setName`, but takes the previous name as an argument.

### Inputs

- `updater`

  1\. Function argument

- `drv`

  2\. Function argument

### Type

```
updateName :: (String -> String) -> Derivation -> Derivation
```

### Examples

**Example 285. `lib.meta.updateName` usage example**

```nix
updateName (oldName: oldName + "-experimental") somePkg
```

Located at [lib/meta.nix:136](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/meta.nix#L136) in `<nixpkgs>`.
