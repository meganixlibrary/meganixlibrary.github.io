---
title: "Signature"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/signature.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Signature"
---

# Signature

**Title:** Signature

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

**Description:** A cryptographic signature along with the name of the key that produced it.

This schema describes the JSON representation of signatures as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Version History

- Version 1: Colon-separated string in the format `<key-name>:<signature-in-Base64>`

- Version 2: Structured object with `keyName` and `sig` fields

| Property                    | Type   | Pattern | Title/Description |
|-----------------------------|--------|---------|-------------------|
| \+ [keyName](#1-property-keyname) | string | No      | Key Name          |
| \+ [sig](#2-property-sig)     | string | No      | Signature Data    |

## 1. Property `keyName`

**Title:** Key Name

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The name of the key used to produce this signature

## 2. Property `sig`

**Title:** Signature Data

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The raw signature bytes, Base64-encoded

------------------------------------------------------------------------

## Examples

### Simple signature

```json
{
    "keyName": "cache.nixos.org-1",
    "sig": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
}
```
