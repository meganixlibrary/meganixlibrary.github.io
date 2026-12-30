---
title: "Store: Structure"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#structure"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

#### 2.1.1.6. Property `ca`

**Title:** Content Address

|                           |                              |
|---------------------------|------------------------------|
| **Type**                  | `combining`                  |
| **Required**              | Yes                          |
| **Additional properties** | Any type allowed             |
| **Defined in**            | #/\$defs/base/properties/ca |

**Description:** If the store object is [content-addressed](../../../store/store-object/content-address.md), this is the content address of this store object's file system object, used to compute its store path. Otherwise (i.e. if it is [input-addressed](../../../glossary.md#input-addressed-store-object)), this is `null`.

| One of(Option)                    |
|-----------------------------------|
| [item 0](structure.md#21161-property-item-0)          |
| [Content Address](structure.md#21162-property-content-address) |

##### 2.1.1.6.1. Property `item 0`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `null`

##### 2.1.1.6.2. Property `Content Address`

**Title:** Content Address

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | No |
| **Additional properties** | Not allowed |
| **Defined in** | [JSON format for `ContentAddress`](../content-address.md) |

**Description:** This schema describes the JSON representation of Nix's `ContentAddress` type, which conveys information about [content-addressing store objects](../../../store/store-object/content-address.md).

> **Note:** For current methods of content addressing, this data type is a bit suspicious, because it is neither simply a content address of a file system object (the `method` is richer), nor simply a content address of a store object (the `hash` doesn't account for the references). It should thus only be used in contexts where the references are also known / otherwise made tamper-resistant.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [method](structure.md#211621-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hash](structure.md#211622-property-hash) | string | No | Content Address |

##### 2.1.1.6.2.1. Property `method`

**Title:** Content-Addressing Method

|                |                                                    |
|----------------|----------------------------------------------------|
| **Type**       | `enum (of string)`                                 |
| **Required**   | Yes                                                |
| **Defined in** | [JSON format for `ContentAddress`](../content-address.md#1-property-method) |

**Description:** A string representing the [method](../../../store/store-object/content-address.md) of content addressing that is chosen.

Valid method strings are:

- [`flat`](../../../store/store-object/content-address.md#flat) (provided the contents are a single file)
- [`nar`](../../../store/store-object/content-address.md#nix-archive)
- [`text`](../../../store/store-object/content-address.md#text)
- [`git`](../../../store/store-object/content-address.md#git)

Must be one of:

- "flat"
- "nar"
- "text"
- "git"

##### 2.1.1.6.2.2. Property `hash`

**Title:** Content Address

|                |                                          |
|----------------|------------------------------------------|
| **Type**       | `string`                                 |
| **Required**   | Yes                                      |
| **Defined in** | [JSON format for `Hash`](../hash.md) |

**Description:** This would be the content-address itself.

For all current methods, this is just a content address of the file system object of the store object, [as described in the store chapter](../../../store/file-system-object/content-address.md), and not of the store object as a whole. In particular, the references of the store object are *not* taken into account with this hash (and currently-supported methods).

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

#### 2.1.1.7. Property `storeDir`

**Title:** Store Directory

|                |                                    |
|----------------|------------------------------------|
| **Type**       | `string`                           |
| **Required**   | Yes                                |
| **Defined in** | #/\$defs/base/properties/storeDir |

**Description:** The [path to the store directory](../../../store/store-path.md#store-directory-path) this store object belongs within (e.g. `/nix/store`).

#### 2.1.1.8. Property `deriver`

**Title:** Deriver

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |

**Description:** If known, the path to the [store derivation](../../../glossary.md#store-derivation) from which this store object was produced. Otherwise `null`.

> This is an "impure" field that may not be included in certain contexts.

| One of(Option)               |
|------------------------------|
| [Store Path](structure.md#21181-property-store-path) |
| [item 1](structure-2.md#21182-property-item-1)     |

##### 2.1.1.8.1. Property `Store Path`

**Title:** Store Path

|                        |                        |
|------------------------|------------------------|
| **Type**               | `string`               |
| **Required**           | No                     |
| **Same definition as** | [path](2-property-contents.md#2112-property-path) |

**Description:** A [store path](../../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.
