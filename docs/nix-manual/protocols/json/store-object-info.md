---
title: "Store Object Info v3"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store-object-info.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store Object Info"
---

# Store Object Info v3

**Title:** Store Object Info v3

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

**Description:** Information about a [store object](../../store/store-object.md).

This schema describes the JSON representation of store object metadata as returned by commands like [`nix path-info --json`](../../command-ref/new-cli/nix3-path-info.md).

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

### Field Categories

Store object information can come in a few different variations.

Firstly, "impure" fields, which contain non-intrinsic information about the store object, may or may not be included.

Second, binary cache stores have extra non-intrinsic infomation about the store objects they contain.

Thirdly, [`nix path-info --json --closure-size`](../../command-ref/new-cli/nix3-path-info.md#--closure-size---s) can compute some extra information about not just the single store object in question, but the store object and its [closure](../../glossary.md#closure).

The impure and NAR fields are grouped into separate variants below. See their descriptions for additional information. The closure fields however as just included as optional fields, to avoid a combinatorial explosion of variants.

| One of(Option)                                                     |
|--------------------------------------------------------------------|
| [Store Object Info](#1-property-store-object-info)                                 |
| [Store Object Info with Impure Fields](#2-property-store-object-info-with-impure-fields)              |
| [Store Object Info with Impure fields and NAR Info](#3-property-store-object-info-with-impure-fields-and-nar-info) |

## 1. Property `Store Object Info`

**Title:** Store Object Info

|                           |                |
|---------------------------|----------------|
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | #/\$defs/base |

**Description:** Basic store object metadata containing only intrinsic properties. This is the minimal set of fields that describe what a store object contains.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [version](#11-property-version) | const | No | Format version (must be 3) |
| \- [path](#12-property-path) | string | No | Store Path |
| \+ [narHash](#13-property-narhash) | string | No | NAR Hash |
| \+ [narSize](#14-property-narsize) | integer | No | NAR Size |
| \+ [references](#15-property-references) | array | No | References |
| \+ [ca](#16-property-ca) | Combination | No | Content Address |
| \+ [storeDir](#17-property-storedir) | string | No | Store Directory |

### 1.1. Property `version`

**Title:** Format version (must be 3)

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** Must be `3`. This is a guard that allows us to continue evolving this format. Here is the rough version history:

- Version 0: `.narinfo` line-oriented format

- Version 1: Original JSON format, with ugly `"r:sha256"` inherited from `.narinfo` format.

- Version 2: Use structured JSON type for `ca`

- Version 3: Use structured JSON type for `signatures`

Specific value: `3`

### 1.2. Property `path`

**Title:** Store Path

|                |                                               |
|----------------|-----------------------------------------------|
| **Type**       | `string`                                      |
| **Required**   | No                                            |
| **Defined in** | [JSON format for `StorePath`](store-path.md) |

**Description:** [Store path](../../store/store-path.md) to the given store object.

Note: This field may not be present in all contexts, such as when the path is used as the key and the the store object info the value in map.

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

### 1.3. Property `narHash`

**Title:** NAR Hash

|                |                                          |
|----------------|------------------------------------------|
| **Type**       | `string`                                 |
| **Required**   | Yes                                      |
| **Defined in** | [JSON format for `Hash`](hash.md) |

**Description:** Hash of the [file system object](../../store/file-system-object.md) part of the store object when serialized as a [Nix Archive](../../store/file-system-object/content-address.md#nix-archive-nar).

**Examples:**

```json
"sha256-ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0="
```

```json
"sha512-IEqPxt2oLwoM7XvrjgikFlfBbvRosiioJ5vjMacDwzWW/RXBOxsH+aodO+pXeJygMa2Fx6cd1wNU7GMSOMo0RQ=="
```

| Restrictions |  |
|----|----|
| **Must match regular expression** | `^(blake3\|md5\|sha1\|sha256\|sha512)-[A-Za-z0-9+/]+=*$` [Test](https://regex101.com/?regex=%5E%28blake3%7Cmd5%7Csha1%7Csha256%7Csha512%29-%5BA-Za-z0-9%2B%2F%5D%2B%3D%2A%24&testString=%22sha256-ungWv48Bz%2BpBQUDeXa4iI7ADYaOWF3qctBD%2FYfIAFa0%3D%22) |

### 1.4. Property `narSize`

**Title:** NAR Size

|              |           |
|--------------|-----------|
| **Type**     | `integer` |
| **Required** | Yes       |

**Description:** Size of the [file system object](../../store/file-system-object.md) part of the store object when serialized as a [Nix Archive](../../store/file-system-object/content-address.md#nix-archive-nar).

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

### 1.5. Property `references`

**Title:** References

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** An array of [store paths](../../store/store-path.md), possibly including this one.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Store Path](#151-store-path) | A [store path](../../store/store-path.md) identifying a store object. ... |

#### 1.5.1. Store Path

**Title:** Store Path

|                        |                        |
|------------------------|------------------------|
| **Type**               | `string`               |
| **Required**           | No                     |
| **Same definition as** | [path](#12-property-path) |

**Description:** A [store path](../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Format

Store paths in JSON are represented as strings containing just the hash and name portion, without the store directory prefix.

For example: `"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"`

(If the store dir is `/nix/store`, then this corresponds to the path `/nix/store/g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv`.)

## Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

### 1.6. Property `ca`

**Title:** Content Address

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |

**Description:** If the store object is [content-addressed](../../store/store-object/content-address.md), this is the content address of this store object's file system object, used to compute its store path. Otherwise (i.e. if it is [input-addressed](../../glossary.md#input-addressed-store-object)), this is `null`.

| One of(Option)                    |
|-----------------------------------|
| [item 0](#161-property-item-0)          |
| [Content Address](#162-property-content-address) |

#### 1.6.1. Property `item 0`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `null`

#### 1.6.2. Property `Content Address`

**Title:** Content Address

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | No |
| **Additional properties** | Not allowed |
| **Defined in** | [JSON format for `ContentAddress`](content-address.md) |

**Description:** This schema describes the JSON representation of Nix's `ContentAddress` type, which conveys information about [content-addressing store objects](../../store/store-object/content-address.md).

> **Note:** For current methods of content addressing, this data type is a bit suspicious, because it is neither simply a content address of a file system object (the `method` is richer), nor simply a content address of a store object (the `hash` doesn't account for the references). It should thus only be used in contexts where the references are also known / otherwise made tamper-resistant.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [method](#1621-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hash](#1622-property-hash) | string | No | Content Address |

##### 1.6.2.1. Property `method`

**Title:** Content-Addressing Method

|                |                                                    |
|----------------|----------------------------------------------------|
| **Type**       | `enum (of string)`                                 |
| **Required**   | Yes                                                |
| **Defined in** | [JSON format for `ContentAddress`](content-address.md#1-property-method) |

**Description:** A string representing the [method](../../store/store-object/content-address.md) of content addressing that is chosen.

Valid method strings are:

- [`flat`](../../store/store-object/content-address.md#flat) (provided the contents are a single file)
- [`nar`](../../store/store-object/content-address.md#nix-archive)
- [`text`](../../store/store-object/content-address.md#text)
- [`git`](../../store/store-object/content-address.md#git)

Must be one of:

- "flat"
- "nar"
- "text"
- "git"

##### 1.6.2.2. Property `hash`

**Title:** Content Address

|                |                                          |
|----------------|------------------------------------------|
| **Type**       | `string`                                 |
| **Required**   | Yes                                      |
| **Defined in** | [JSON format for `Hash`](hash.md) |

**Description:** This would be the content-address itself.

For all current methods, this is just a content address of the file system object of the store object, [as described in the store chapter](../../store/file-system-object/content-address.md), and not of the store object as a whole. In particular, the references of the store object are *not* taken into account with this hash (and currently-supported methods).

**Examples:**

```json
"sha256-ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0="
```

```json
"sha512-IEqPxt2oLwoM7XvrjgikFlfBbvRosiioJ5vjMacDwzWW/RXBOxsH+aodO+pXeJygMa2Fx6cd1wNU7GMSOMo0RQ=="
```

| Restrictions |  |
|----|----|
| **Must match regular expression** | `^(blake3\|md5\|sha1\|sha256\|sha512)-[A-Za-z0-9+/]+=*$` [Test](https://regex101.com/?regex=%5E%28blake3%7Cmd5%7Csha1%7Csha256%7Csha512%29-%5BA-Za-z0-9%2B%2F%5D%2B%3D%2A%24&testString=%22sha256-ungWv48Bz%2BpBQUDeXa4iI7ADYaOWF3qctBD%2FYfIAFa0%3D%22) |

### 1.7. Property `storeDir`

**Title:** Store Directory

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The [path to the store directory](../../store/store-path.md#store-directory-path) this store object belongs within (e.g. `/nix/store`).

## 2. Property `Store Object Info with Impure Fields`

**Title:** Store Object Info with Impure Fields

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Not allowed      |
| **Defined in**            | #/\$defs/impure |

**Description:** Store object metadata including impure fields that are not *intrinsic* properties. In other words, the same store object in different stores could have different values for these impure fields.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [version](#21-property-version) | const | No | Format version (must be 3) |
| \- [path](#22-property-path) | string | No | Store Path |
| \+ [narHash](#23-property-narhash) | string | No | NAR Hash |
| \+ [narSize](#24-property-narsize) | integer | No | NAR Size |
| \+ [references](#25-property-references) | array | No | References |
| \+ [ca](#26-property-ca) | object | No | Content Address |
| \+ [storeDir](#27-property-storedir) | string | No | Store Directory |
| \+ [deriver](#28-property-deriver) | Combination | No | Deriver |
| \+ [registrationTime](#29-property-registrationtime) | integer or null | No | Registration Time |
| \+ [ultimate](#210-property-ultimate) | boolean | No | Ultimate |
| \+ [signatures](#211-property-signatures) | array | No | Signatures |
| \- [closureSize](#212-property-closuresize) | integer | No | Closure Size |

### 2.1. Property `version`

**Title:** Format version (must be 3)

|                |                                   |
|----------------|-----------------------------------|
| **Type**       | `const`                           |
| **Required**   | Yes                               |
| **Defined in** | #/\$defs/base/properties/version |

**Description:** Must be `3`. This is a guard that allows us to continue evolving this format. Here is the rough version history:

- Version 0: `.narinfo` line-oriented format

- Version 1: Original JSON format, with ugly `"r:sha256"` inherited from `.narinfo` format.

- Version 2: Use structured JSON type for `ca`

- Version 3: Use structured JSON type for `signatures`

Specific value: `3`

### 2.2. Property `path`

**Title:** Store Path

|                |                                |
|----------------|--------------------------------|
| **Type**       | `string`                       |
| **Required**   | No                             |
| **Defined in** | #/\$defs/base/properties/path |

**Description:** [Store path](../../store/store-path.md) to the given store object.

Note: This field may not be present in all contexts, such as when the path is used as the key and the the store object info the value in map.

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

### 2.3. Property `narHash`

**Title:** NAR Hash

|                |                                   |
|----------------|-----------------------------------|
| **Type**       | `string`                          |
| **Required**   | Yes                               |
| **Defined in** | #/\$defs/base/properties/narHash |

**Description:** Hash of the [file system object](../../store/file-system-object.md) part of the store object when serialized as a [Nix Archive](../../store/file-system-object/content-address.md#nix-archive-nar).

**Examples:**

```json
"sha256-ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0="
```

```json
"sha512-IEqPxt2oLwoM7XvrjgikFlfBbvRosiioJ5vjMacDwzWW/RXBOxsH+aodO+pXeJygMa2Fx6cd1wNU7GMSOMo0RQ=="
```

| Restrictions |  |
|----|----|
| **Must match regular expression** | `^(blake3\|md5\|sha1\|sha256\|sha512)-[A-Za-z0-9+/]+=*$` [Test](https://regex101.com/?regex=%5E%28blake3%7Cmd5%7Csha1%7Csha256%7Csha512%29-%5BA-Za-z0-9%2B%2F%5D%2B%3D%2A%24&testString=%22sha256-ungWv48Bz%2BpBQUDeXa4iI7ADYaOWF3qctBD%2FYfIAFa0%3D%22) |

### 2.4. Property `narSize`

**Title:** NAR Size

|                |                                   |
|----------------|-----------------------------------|
| **Type**       | `integer`                         |
| **Required**   | Yes                               |
| **Defined in** | #/\$defs/base/properties/narSize |

**Description:** Size of the [file system object](../../store/file-system-object.md) part of the store object when serialized as a [Nix Archive](../../store/file-system-object/content-address.md#nix-archive-nar).

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

### 2.5. Property `references`

**Title:** References

|                |                                      |
|----------------|--------------------------------------|
| **Type**       | `array`                              |
| **Required**   | Yes                                  |
| **Defined in** | #/\$defs/base/properties/references |

**Description:** An array of [store paths](../../store/store-path.md), possibly including this one.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Store Path](#251-store-path) | A [store path](../../store/store-path.md) identifying a store object. ... |

#### 2.5.1. Store Path

**Title:** Store Path

|                        |                        |
|------------------------|------------------------|
| **Type**               | `string`               |
| **Required**           | No                     |
| **Same definition as** | [path](#12-property-path) |

**Description:** A [store path](../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Format

Store paths in JSON are represented as strings containing just the hash and name portion, without the store directory prefix.

For example: `"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"`

(If the store dir is `/nix/store`, then this corresponds to the path `/nix/store/g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv`.)

## Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

### 2.6. Property `ca`

**Title:** Content Address

|                           |                              |
|---------------------------|------------------------------|
| **Type**                  | `combining`                  |
| **Required**              | Yes                          |
| **Additional properties** | Any type allowed             |
| **Defined in**            | #/\$defs/base/properties/ca |

**Description:** If the store object is [content-addressed](../../store/store-object/content-address.md), this is the content address of this store object's file system object, used to compute its store path. Otherwise (i.e. if it is [input-addressed](../../glossary.md#input-addressed-store-object)), this is `null`.

| One of(Option)                    |
|-----------------------------------|
| [item 0](#261-property-item-0)          |
| [Content Address](#262-property-content-address) |

#### 2.6.1. Property `item 0`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `null`

#### 2.6.2. Property `Content Address`

**Title:** Content Address

|                           |                                   |
|---------------------------|-----------------------------------|
| **Type**                  | `object`                          |
| **Required**              | No                                |
| **Additional properties** | Not allowed                       |
| **Same definition as**    | [Content Address](#162-property-content-address) |

**Description:** This schema describes the JSON representation of Nix's `ContentAddress` type, which conveys information about [content-addressing store objects](../../store/store-object/content-address.md).

> **Note:** For current methods of content addressing, this data type is a bit suspicious, because it is neither simply a content address of a file system object (the `method` is richer), nor simply a content address of a store object (the `hash` doesn't account for the references). It should thus only be used in contexts where the references are also known / otherwise made tamper-resistant.

### 2.7. Property `storeDir`

**Title:** Store Directory

|                |                                    |
|----------------|------------------------------------|
| **Type**       | `string`                           |
| **Required**   | Yes                                |
| **Defined in** | #/\$defs/base/properties/storeDir |

**Description:** The [path to the store directory](../../store/store-path.md#store-directory-path) this store object belongs within (e.g. `/nix/store`).

### 2.8. Property `deriver`

**Title:** Deriver

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |

**Description:** If known, the path to the [store derivation](../../glossary.md#store-derivation) from which this store object was produced. Otherwise `null`.

> This is an "impure" field that may not be included in certain contexts.

| One of(Option)               |
|------------------------------|
| [Store Path](#281-property-store-path) |
| [item 1](#282-property-item-1)     |

#### 2.8.1. Property `Store Path`

**Title:** Store Path

|                        |                        |
|------------------------|------------------------|
| **Type**               | `string`               |
| **Required**           | No                     |
| **Same definition as** | [path](#12-property-path) |

**Description:** A [store path](../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Format

Store paths in JSON are represented as strings containing just the hash and name portion, without the store directory prefix.

For example: `"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"`

(If the store dir is `/nix/store`, then this corresponds to the path `/nix/store/g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv`.)

## Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

#### 2.8.2. Property `item 1`

|              |        |
|--------------|--------|
| **Type**     | `null` |
| **Required** | No     |

### 2.9. Property `registrationTime`

**Title:** Registration Time

|              |                   |
|--------------|-------------------|
| **Type**     | `integer or null` |
| **Required** | Yes               |

**Description:** If known, when this derivation was added to the store (Unix timestamp). Otherwise `null`.

> This is an "impure" field that may not be included in certain contexts.

### 2.10. Property `ultimate`

**Title:** Ultimate

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether this store object is trusted because we built it ourselves, rather than substituted a build product from elsewhere.

> This is an "impure" field that may not be included in certain contexts.

### 2.11. Property `signatures`

**Title:** Signatures

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** Signatures claiming that this store object is what it claims to be. Not relevant for [content-addressed](../../store/store-object/content-address.md) store objects, but useful for [input-addressed](../../glossary.md#input-addressed-store-object) store objects.

> This is an "impure" field that may not be included in certain contexts.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Signature](#2111-signature) | A cryptographic signature along with the name of the key that produced it. ... |

#### 2.11.1. Signature

**Title:** Signature

|                           |                     |
|---------------------------|---------------------|
| **Type**                  | `object`            |
| **Required**              | No                  |
| **Additional properties** | Any type allowed    |
| **Defined in**            | ./signature-v2.yaml |

**Description:** A cryptographic signature along with the name of the key that produced it.

This schema describes the JSON representation of signatures as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Version History

- Version 1: Colon-separated string in the format `<key-name>:<signature-in-Base64>`

- Version 2: Structured object with `keyName` and `sig` fields

| Property                     | Type   | Pattern | Title/Description |
|------------------------------|--------|---------|-------------------|
| \+ [keyName](#21111-property-keyname) | string | No      | Key Name          |
| \+ [sig](#21112-property-sig)     | string | No      | Signature Data    |

##### 2.11.1.1. Property `keyName`

**Title:** Key Name

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The name of the key used to produce this signature

##### 2.11.1.2. Property `sig`

**Title:** Signature Data

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The raw signature bytes, Base64-encoded

### 2.12. Property `closureSize`

**Title:** Closure Size

|              |           |
|--------------|-----------|
| **Type**     | `integer` |
| **Required** | No        |

**Description:** The total size of this store object and every other object in its [closure](../../glossary.md#closure).

> This field is not stored at all, but computed by traversing the other fields across all the store objects in a closure.

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

## 3. Property `Store Object Info with Impure fields and NAR Info`

**Title:** Store Object Info with Impure fields and NAR Info

|                           |                   |
|---------------------------|-------------------|
| **Type**                  | `object`          |
| **Required**              | No                |
| **Additional properties** | Not allowed       |
| **Defined in**            | #/\$defs/narInfo |

**Description:** The store object info in the "binary cache" family of Nix store type contain extra information pertaining to *downloads* of the store object in question. (This store info is called "NAR info", since the downloads take the form of \[Nix Archives\](../../store/file-system-object/content-address.md#serial-nix-archive, and the metadata is served in a file with a `.narinfo` extension.)

This download information, being specific to how the store object happens to be stored and transferred, is also considered to be non-intrinsic / impure.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [version](#31-property-version) | const | No | Format version (must be 3) |
| \- [path](#32-property-path) | string | No | Store Path |
| \+ [narHash](#33-property-narhash) | string | No | NAR Hash |
| \+ [narSize](#34-property-narsize) | integer | No | NAR Size |
| \+ [references](#35-property-references) | array | No | References |
| \+ [ca](#36-property-ca) | object | No | Content Address |
| \+ [storeDir](#37-property-storedir) | string | No | Store Directory |
| \+ [deriver](#38-property-deriver) | object | No | Deriver |
| \+ [registrationTime](#39-property-registrationtime) | integer or null | No | Registration Time |
| \+ [ultimate](#310-property-ultimate) | boolean | No | Ultimate |
| \+ [signatures](#311-property-signatures) | array | No | Signatures |
| \- [closureSize](#312-property-closuresize) | integer | No | Closure Size |
| \+ [url](#313-property-url) | string | No | URL |
| \+ [compression](#314-property-compression) | string | No | Compression |
| \+ [downloadHash](#315-property-downloadhash) | string | No | Download Hash |
| \+ [downloadSize](#316-property-downloadsize) | integer | No | Download Size |
| \- [closureDownloadSize](#317-property-closuredownloadsize) | integer | No | Closure Download Size |

### 3.1. Property `version`

**Title:** Format version (must be 3)

|                        |                            |
|------------------------|----------------------------|
| **Type**               | `const`                    |
| **Required**           | Yes                        |
| **Same definition as** | [version](#21-property-version) |

**Description:** Must be `3`. This is a guard that allows us to continue evolving this format. Here is the rough version history:

- Version 0: `.narinfo` line-oriented format

- Version 1: Original JSON format, with ugly `"r:sha256"` inherited from `.narinfo` format.

- Version 2: Use structured JSON type for `ca`

- Version 3: Use structured JSON type for `signatures`

### 3.2. Property `path`

**Title:** Store Path

|                        |                         |
|------------------------|-------------------------|
| **Type**               | `string`                |
| **Required**           | No                      |
| **Same definition as** | [path](#22-property-path) |

**Description:** [Store path](../../store/store-path.md) to the given store object.

Note: This field may not be present in all contexts, such as when the path is used as the key and the the store object info the value in map.

### 3.3. Property `narHash`

**Title:** NAR Hash

|                        |                            |
|------------------------|----------------------------|
| **Type**               | `string`                   |
| **Required**           | Yes                        |
| **Same definition as** | [narHash](#23-property-narhash) |

**Description:** Hash of the [file system object](../../store/file-system-object.md) part of the store object when serialized as a [Nix Archive](../../store/file-system-object/content-address.md#nix-archive-nar).

### 3.4. Property `narSize`

**Title:** NAR Size

|                        |                            |
|------------------------|----------------------------|
| **Type**               | `integer`                  |
| **Required**           | Yes                        |
| **Same definition as** | [narSize](#24-property-narsize) |

**Description:** Size of the [file system object](../../store/file-system-object.md) part of the store object when serialized as a [Nix Archive](../../store/file-system-object/content-address.md#nix-archive-nar).

### 3.5. Property `references`

**Title:** References

|                        |                               |
|------------------------|-------------------------------|
| **Type**               | `array`                       |
| **Required**           | Yes                           |
| **Same definition as** | [references](#25-property-references) |

**Description:** An array of [store paths](../../store/store-path.md), possibly including this one.

### 3.6. Property `ca`

**Title:** Content Address

|                           |                       |
|---------------------------|-----------------------|
| **Type**                  | `combining`           |
| **Required**              | Yes                   |
| **Additional properties** | Any type allowed      |
| **Same definition as**    | [ca](#26-property-ca) |

**Description:** If the store object is [content-addressed](../../store/store-object/content-address.md), this is the content address of this store object's file system object, used to compute its store path. Otherwise (i.e. if it is [input-addressed](../../glossary.md#input-addressed-store-object)), this is `null`.

### 3.7. Property `storeDir`

**Title:** Store Directory

|                        |                             |
|------------------------|-----------------------------|
| **Type**               | `string`                    |
| **Required**           | Yes                         |
| **Same definition as** | [storeDir](#27-property-storedir) |

**Description:** The [path to the store directory](../../store/store-path.md#store-directory-path) this store object belongs within (e.g. `/nix/store`).

### 3.8. Property `deriver`

**Title:** Deriver

|                           |                                     |
|---------------------------|-------------------------------------|
| **Type**                  | `combining`                         |
| **Required**              | Yes                                 |
| **Additional properties** | Any type allowed                    |
| **Defined in**            | #/\$defs/impure/properties/deriver |

**Description:** If known, the path to the [store derivation](../../glossary.md#store-derivation) from which this store object was produced. Otherwise `null`.

> This is an "impure" field that may not be included in certain contexts.

| One of(Option)                |
|-------------------------------|
| [Store Path](#381-property-store-path) |
| [item 1](#382-property-item-1)     |

#### 3.8.1. Property `Store Path`

**Title:** Store Path

|                        |                         |
|------------------------|-------------------------|
| **Type**               | `string`                |
| **Required**           | No                      |
| **Same definition as** | [path](#12-property-path) |

**Description:** A [store path](../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Format

Store paths in JSON are represented as strings containing just the hash and name portion, without the store directory prefix.

For example: `"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"`

(If the store dir is `/nix/store`, then this corresponds to the path `/nix/store/g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv`.)

## Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

#### 3.8.2. Property `item 1`

|              |        |
|--------------|--------|
| **Type**     | `null` |
| **Required** | No     |

### 3.9. Property `registrationTime`

**Title:** Registration Time

|                |                                              |
|----------------|----------------------------------------------|
| **Type**       | `integer or null`                            |
| **Required**   | Yes                                          |
| **Defined in** | #/\$defs/impure/properties/registrationTime |

**Description:** If known, when this derivation was added to the store (Unix timestamp). Otherwise `null`.

> This is an "impure" field that may not be included in certain contexts.

### 3.10. Property `ultimate`

**Title:** Ultimate

|                |                                      |
|----------------|--------------------------------------|
| **Type**       | `boolean`                            |
| **Required**   | Yes                                  |
| **Defined in** | #/\$defs/impure/properties/ultimate |

**Description:** Whether this store object is trusted because we built it ourselves, rather than substituted a build product from elsewhere.

> This is an "impure" field that may not be included in certain contexts.

### 3.11. Property `signatures`

**Title:** Signatures

|                |                                        |
|----------------|----------------------------------------|
| **Type**       | `array`                                |
| **Required**   | Yes                                    |
| **Defined in** | #/\$defs/impure/properties/signatures |

**Description:** Signatures claiming that this store object is what it claims to be. Not relevant for [content-addressed](../../store/store-object/content-address.md) store objects, but useful for [input-addressed](../../glossary.md#input-addressed-store-object) store objects.

> This is an "impure" field that may not be included in certain contexts.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Signature](#3111-signature) | A cryptographic signature along with the name of the key that produced it. ... |

#### 3.11.1. Signature

**Title:** Signature

|                           |                              |
|---------------------------|------------------------------|
| **Type**                  | `object`                     |
| **Required**              | No                           |
| **Additional properties** | Any type allowed             |
| **Same definition as**    | [Signature](#2111-signature) |

**Description:** A cryptographic signature along with the name of the key that produced it.

This schema describes the JSON representation of signatures as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Version History

- Version 1: Colon-separated string in the format `<key-name>:<signature-in-Base64>`

- Version 2: Structured object with `keyName` and `sig` fields

### 3.12. Property `closureSize`

**Title:** Closure Size

|                |                                         |
|----------------|-----------------------------------------|
| **Type**       | `integer`                               |
| **Required**   | No                                      |
| **Defined in** | #/\$defs/impure/properties/closureSize |

**Description:** The total size of this store object and every other object in its [closure](../../glossary.md#closure).

> This field is not stored at all, but computed by traversing the other fields across all the store objects in a closure.

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

### 3.13. Property `url`

**Title:** URL

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** Where to download a compressed archive of the file system objects of this store object.

> This is an impure "`.narinfo`" field that may not be included in certain contexts.

### 3.14. Property `compression`

**Title:** Compression

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The compression format that the archive is in.

> This is an impure "`.narinfo`" field that may not be included in certain contexts.

### 3.15. Property `downloadHash`

**Title:** Download Hash

|                |                                           |
|----------------|-------------------------------------------|
| **Type**       | `string`                                  |
| **Required**   | Yes                                       |
| **Defined in** | [JSON format for `Hash`](hash.md) |

**Description:** A digest for the compressed archive itself, as opposed to the data contained within.

> This is an impure "`.narinfo`" field that may not be included in certain contexts.

**Examples:**

```json
"sha256-ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0="
```

```json
"sha512-IEqPxt2oLwoM7XvrjgikFlfBbvRosiioJ5vjMacDwzWW/RXBOxsH+aodO+pXeJygMa2Fx6cd1wNU7GMSOMo0RQ=="
```

| Restrictions |  |
|----|----|
| **Must match regular expression** | `^(blake3\|md5\|sha1\|sha256\|sha512)-[A-Za-z0-9+/]+=*$` [Test](https://regex101.com/?regex=%5E%28blake3%7Cmd5%7Csha1%7Csha256%7Csha512%29-%5BA-Za-z0-9%2B%2F%5D%2B%3D%2A%24&testString=%22sha256-ungWv48Bz%2BpBQUDeXa4iI7ADYaOWF3qctBD%2FYfIAFa0%3D%22) |

### 3.16. Property `downloadSize`

**Title:** Download Size

|              |           |
|--------------|-----------|
| **Type**     | `integer` |
| **Required** | Yes       |

**Description:** The size of the compressed archive itself.

> This is an impure "`.narinfo`" field that may not be included in certain contexts.

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

### 3.17. Property `closureDownloadSize`

**Title:** Closure Download Size

|              |           |
|--------------|-----------|
| **Type**     | `integer` |
| **Required** | No        |

**Description:** The total size of the compressed archive itself for this object, and the compressed archive of every object in this object's [closure](../../glossary.md#closure).

> This is an impure "`.narinfo`" field that may not be included in certain contexts.

> This field is not stored at all, but computed by traversing the other fields across all the store objects in a closure.

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

------------------------------------------------------------------------

## Examples

### Minimal store object (content-addressed)

```json
{
  "ca": {
    "hash": "sha256-EMIJ+giQ/gLIWoxmPKjno3zHZrxbGymgzGGyZvZBIdM=",
    "method": "nar"
  },
  "narHash": "sha256-FePFYIlMuycIXPZbWi7LGEiMmZSX9FMbaQenWBzm1Sc=",
  "narSize": 34878,
  "references": [
    "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar",
    "n5wkd9frr45pa74if5gpz9j7mifg27fh-foo"
  ],
  "storeDir": "/nix/store",
  "version": 3
}
```

### Store object with impure fields

```json
{
  "ca": {
    "hash": "sha256-EMIJ+giQ/gLIWoxmPKjno3zHZrxbGymgzGGyZvZBIdM=",
    "method": "nar"
  },
  "deriver": "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar.drv",
  "narHash": "sha256-FePFYIlMuycIXPZbWi7LGEiMmZSX9FMbaQenWBzm1Sc=",
  "narSize": 34878,
  "references": [
    "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar",
    "n5wkd9frr45pa74if5gpz9j7mifg27fh-foo"
  ],
  "registrationTime": 23423,
  "signatures": [
    {
      "keyName": "asdf",
      "sig": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=="
    },
    {
      "keyName": "qwer",
      "sig": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=="
    }
  ],
  "storeDir": "/nix/store",
  "ultimate": true,
  "version": 3
}
```

### Minimal store object (empty)

```json
{
  "ca": null,
  "narHash": "sha256-FePFYIlMuycIXPZbWi7LGEiMmZSX9FMbaQenWBzm1Sc=",
  "narSize": 0,
  "references": [],
  "storeDir": "/nix/store",
  "version": 3
}
```

### Store object with all impure fields

```json
{
  "ca": null,
  "deriver": null,
  "narHash": "sha256-FePFYIlMuycIXPZbWi7LGEiMmZSX9FMbaQenWBzm1Sc=",
  "narSize": 0,
  "references": [],
  "registrationTime": null,
  "signatures": [],
  "storeDir": "/nix/store",
  "ultimate": false,
  "version": 3
}
```

### NAR info (minimal)

```json
{
  "ca": {
    "hash": "sha256-EMIJ+giQ/gLIWoxmPKjno3zHZrxbGymgzGGyZvZBIdM=",
    "method": "nar"
  },
  "narHash": "sha256-FePFYIlMuycIXPZbWi7LGEiMmZSX9FMbaQenWBzm1Sc=",
  "narSize": 34878,
  "references": [
    "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar",
    "n5wkd9frr45pa74if5gpz9j7mifg27fh-foo"
  ],
  "storeDir": "/nix/store",
  "version": 3
}
```

### NAR info (with binary cache fields)

```json
{
  "ca": {
    "hash": "sha256-EMIJ+giQ/gLIWoxmPKjno3zHZrxbGymgzGGyZvZBIdM=",
    "method": "nar"
  },
  "compression": "xz",
  "deriver": "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar.drv",
  "downloadHash": "sha256-FePFYIlMuycIXPZbWi7LGEiMmZSX9FMbaQenWBzm1Sc=",
  "downloadSize": 4029176,
  "narHash": "sha256-FePFYIlMuycIXPZbWi7LGEiMmZSX9FMbaQenWBzm1Sc=",
  "narSize": 34878,
  "references": [
    "g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-bar",
    "n5wkd9frr45pa74if5gpz9j7mifg27fh-foo"
  ],
  "registrationTime": 23423,
  "signatures": [
    {
      "keyName": "asdf",
      "sig": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=="
    },
    {
      "keyName": "qwer",
      "sig": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=="
    }
  ],
  "storeDir": "/nix/store",
  "ultimate": true,
  "url": "nar/1w1fff338fvdw53sqgamddn1b2xgds473pv6y13gizdbqjv4i5p3.nar.xz",
  "version": 3
}
```
