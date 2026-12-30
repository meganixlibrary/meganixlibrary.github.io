---
title: "lib.gvariant"
source: "nixpkgs-lib"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-functions-library-gvariant"
license: "MIT"
---

# lib.gvariant

GVariant formatted string serialization functions

## `lib.gvariant.isGVariant`

Check if a value is a GVariant value

### Inputs

- `v`

  value to check

### Type

```
isGVariant :: Any -> Bool
```

Located at [lib/gvariant.nix:70](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L70) in `<nixpkgs>`.

## `lib.gvariant.mkArray`

Returns the GVariant array from the given type of the elements and a Nix list.

### Inputs

- `elems`

  1\. Function argument

### Type

```
mkArray :: [Any] -> GVariant
```

### Examples

**Example 217. `lib.gvariant.mkArray` usage example**

```nix
# Creating a string array
lib.gvariant.mkArray [ "a" "b" "c" ]
```

Located at [lib/gvariant.nix:192](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L192) in `<nixpkgs>`.

## `lib.gvariant.mkBoolean`

Returns the GVariant boolean from the given Nix bool value.

### Inputs

- `v`

  1\. Function argument

### Type

```
mkBoolean :: Bool -> GVariant
```

Located at [lib/gvariant.nix:435](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L435) in `<nixpkgs>`.

## `lib.gvariant.mkDictionaryEntry`

Returns the GVariant dictionary entry from the given key and value.

### Inputs

- `name`

  The key of the entry

- `value`

  The value of the entry

### Type

```
mkDictionaryEntry :: String -> Any -> GVariant
```

### Examples

**Example 218. `lib.gvariant.mkDictionaryEntry` usage example**

```nix
# A dictionary describing an Epiphany’s search provider
[
  (lib.gvariant.mkDictionaryEntry "url" (lib.gvariant.mkVariant "https://duckduckgo.com/?q=%s&t=epiphany"))
  (lib.gvariant.mkDictionaryEntry "bang" (lib.gvariant.mkVariant "!d"))
  (lib.gvariant.mkDictionaryEntry "name" (lib.gvariant.mkVariant "DuckDuckGo"))
]
```

Located at [lib/gvariant.nix:316](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L316) in `<nixpkgs>`.

## `lib.gvariant.mkDouble`

Returns the GVariant double from the given Nix float value.

### Inputs

- `v`

  1\. Function argument

### Type

```
mkDouble :: Float -> GVariant
```

Located at [lib/gvariant.nix:592](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L592) in `<nixpkgs>`.

## `lib.gvariant.mkEmptyArray`

Returns the GVariant array from the given empty Nix list.

### Inputs

- `elemType`

  1\. Function argument

### Type

```
mkEmptyArray :: GVariantType -> GVariant
```

### Examples

**Example 219. `lib.gvariant.mkEmptyArray` usage example**

```nix
# Creating an empty string array
lib.gvariant.mkEmptyArray (lib.gvariant.type.string)
```

Located at [lib/gvariant.nix:236](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L236) in `<nixpkgs>`.

## `lib.gvariant.mkInt16`

Returns the GVariant int16 from the given Nix int value.

### Type

```
mkInt16 :: Int -> GVariant
```

Located at [lib/gvariant.nix:509](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L509) in `<nixpkgs>`.

## `lib.gvariant.mkInt32`

Returns the GVariant int32 from the given Nix int value.

### Inputs

- `v`

  1\. Function argument

### Type

```
mkInt32 :: Int -> GVariant
```

Located at [lib/gvariant.nix:537](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L537) in `<nixpkgs>`.

## `lib.gvariant.mkInt64`

Returns the GVariant int64 from the given Nix int value.

### Type

```
mkInt64 :: Int -> GVariant
```

Located at [lib/gvariant.nix:564](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L564) in `<nixpkgs>`.

## `lib.gvariant.mkJust`

Returns the GVariant just from the given Nix value.

### Inputs

- `elem`

  1\. Function argument

### Type

```
mkJust :: Any -> GVariant
```

Located at [lib/gvariant.nix:387](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L387) in `<nixpkgs>`.

## `lib.gvariant.mkMaybe`

Returns the GVariant maybe from the given element type.

### Inputs

- `elemType`

  1\. Function argument

- `elem`

  2\. Function argument

### Type

```
mkMaybe :: GVariantType -> Any -> GVariant
```

Located at [lib/gvariant.nix:347](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L347) in `<nixpkgs>`.

## `lib.gvariant.mkNothing`

Returns the GVariant nothing from the given element type.

### Inputs

- `elemType`

  1\. Function argument

### Type

```
mkNothing :: GVariantType -> GVariant
```

Located at [lib/gvariant.nix:370](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L370) in `<nixpkgs>`.

## `lib.gvariant.mkObjectpath`

Returns the GVariant object path from the given Nix string value.

### Inputs

- `v`

  1\. Function argument

### Type

```
mkObjectpath :: String -> GVariant
```

Located at [lib/gvariant.nix:482](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L482) in `<nixpkgs>`.

## `lib.gvariant.mkString`

Returns the GVariant string from the given Nix string value.

### Inputs

- `v`

  1\. Function argument

### Type

```
mkString :: String -> GVariant
```

Located at [lib/gvariant.nix:457](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L457) in `<nixpkgs>`.

## `lib.gvariant.mkTuple`

Returns the GVariant tuple from the given Nix list.

### Inputs

- `elems`

  1\. Function argument

### Type

```
mkTuple :: [Any] -> GVariant
```

Located at [lib/gvariant.nix:409](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L409) in `<nixpkgs>`.

## `lib.gvariant.mkUchar`

Returns the GVariant uchar from the given Nix int value.

### Type

```
mkUchar :: Int -> GVariant
```

Located at [lib/gvariant.nix:498](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L498) in `<nixpkgs>`.

## `lib.gvariant.mkUint16`

Returns the GVariant uint16 from the given Nix int value.

### Type

```
mkUint16 :: Int -> GVariant
```

Located at [lib/gvariant.nix:520](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L520) in `<nixpkgs>`.

## `lib.gvariant.mkUint32`

Returns the GVariant uint32 from the given Nix int value.

### Type

```
mkUint32 :: Int -> GVariant
```

Located at [lib/gvariant.nix:553](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L553) in `<nixpkgs>`.

## `lib.gvariant.mkUint64`

Returns the GVariant uint64 from the given Nix int value.

### Type

```
mkUint64 :: Int -> GVariant
```

Located at [lib/gvariant.nix:575](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L575) in `<nixpkgs>`.

## `lib.gvariant.mkValue`

Returns the GVariant value that most closely matches the given Nix value. If no GVariant value can be found unambiguously then error is thrown.

### Inputs

- `v`

  1\. Function argument

### Type

```
mkValue :: Any -> GVariant
```

Located at [lib/gvariant.nix:135](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L135) in `<nixpkgs>`.

## `lib.gvariant.mkVariant`

Returns the GVariant variant from the given Nix value. Variants are containers of different GVariant type.

### Inputs

- `elem`

  1\. Function argument

### Type

```
mkVariant :: Any -> GVariant
```

### Examples

**Example 220. `lib.gvariant.mkVariant` usage example**

```nix
lib.gvariant.mkArray [
  (lib.gvariant.mkVariant "a string")
  (lib.gvariant.mkVariant (lib.gvariant.mkInt32 1))
]
```

Located at [lib/gvariant.nix:272](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/gvariant.nix#L272) in `<nixpkgs>`.
