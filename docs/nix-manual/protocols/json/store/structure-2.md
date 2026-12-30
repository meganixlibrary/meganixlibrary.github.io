---
title: "Store: Structure"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#structure-1"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

##### 2.1.1.8.2. Property `item 1`

|              |        |
|--------------|--------|
| **Type**     | `null` |
| **Required** | No     |

#### 2.1.1.9. Property `registrationTime`

**Title:** Registration Time

|              |                   |
|--------------|-------------------|
| **Type**     | `integer or null` |
| **Required** | Yes               |

**Description:** If known, when this derivation was added to the store (Unix timestamp). Otherwise `null`.

> This is an "impure" field that may not be included in certain contexts.

#### 2.1.1.10. Property `ultimate`

**Title:** Ultimate

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether this store object is trusted because we built it ourselves, rather than substituted a build product from elsewhere.

> This is an "impure" field that may not be included in certain contexts.

#### 2.1.1.11. Property `signatures`

**Title:** Signatures

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** Signatures claiming that this store object is what it claims to be. Not relevant for [content-addressed](../../../store/store-object/content-address.md) store objects, but useful for [input-addressed](../../../glossary.md#input-addressed-store-object) store objects.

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
| [Signature](structure-2.md#211111-signature) | A cryptographic signature along with the name of the key that produced it. ... |

##### 2.1.1.11.1. Signature

**Title:** Signature

|                           |                     |
|---------------------------|---------------------|
| **Type**                  | `object`            |
| **Required**              | No                  |
| **Additional properties** | Any type allowed    |
| **Defined in**            | ./signature-v2.yaml |

**Description:** A cryptographic signature along with the name of the key that produced it.

This schema describes the JSON representation of signatures as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.
