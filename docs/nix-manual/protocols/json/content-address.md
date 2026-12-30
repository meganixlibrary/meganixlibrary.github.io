---
title: "Content Address"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/content-address.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Content Address"
---

# Content Address

**Title:** Content Address

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** This schema describes the JSON representation of Nix's `ContentAddress` type, which conveys information about [content-addressing store objects](../../store/store-object/content-address.md).

> **Note:** For current methods of content addressing, this data type is a bit suspicious, because it is neither simply a content address of a file system object (the `method` is richer), nor simply a content address of a store object (the `hash` doesn't account for the references). It should thus only be used in contexts where the references are also known / otherwise made tamper-resistant.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [method](#1-property-method) | enum (of string) | No | Content-Addressing Method |
| \+ [hash](#2-property-hash) | string | No | Content Address |

## 1. Property `method`

**Title:** Content-Addressing Method

|                |                                                   |
|----------------|---------------------------------------------------|
| **Type**       | `enum (of string)`                                |
| **Required**   | Yes                                               |
| **Defined in** | [JSON format for `ContentAddress`](#1-property-method) |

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

## 2. Property `hash`

**Title:** Content Address

|                |                                         |
|----------------|-----------------------------------------|
| **Type**       | `string`                                |
| **Required**   | Yes                                     |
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

------------------------------------------------------------------------

## Examples

### [Text](../../store/store-object/content-address.md#text) method

```json
{
  "hash": "sha256-8OTC92xYkW7CWPJGhRvqCR0U1CR6L8PhhpRGGxgW4Ts=",
  "method": "text"
}
```

### [Nix Archive](../../store/store-object/content-address.md#nix-archive) method

```json
{
  "hash": "sha256-9vLqj0XYoFfJVmoz+ZR02i5camYE1zYSFlDicwxvsKM=",
  "method": "nar"
}
```
