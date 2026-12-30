---
title: "Store"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
---

# Store

**Title:** Store

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

**Description:** Experimental JSON representation of a Nix [Store](../../store/index.md).

This schema describes the JSON serialization of a Nix store. We use it for (de)serializing in-memory "dummy stores" used for testing, but in principle the data represented in this schema could live in any type of store.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

| Property                        | Type   | Pattern | Title/Description   |
|---------------------------------|--------|---------|---------------------|
| \+ [config](store/1-property-config.md)      | object | No      | Store Configuration |
| \+ [contents](store/2-property-contents.md)    | object | No      | Store Objects       |
| \+ [derivations](store/3-property-derivations.md) | object | No      | Derivations         |
| \+ [buildTrace](store/4-property-buildtrace.md)  | object | No      | Build Trace         |

## Parts of this page

- [1. Property config](store/1-property-config.md)
- [2. Property contents](store/2-property-contents.md)
- [Format](store/format.md)
- [Structure](store/structure.md)
- [Format](store/format-2.md)
- [Structure](store/structure-2.md)
- [Version History](store/version-history.md)
- [3. Property derivations](store/3-property-derivations.md)
- [Format](store/format-3.md)
- [Structure](store/structure-3.md)
- [4. Property buildTrace](store/4-property-buildtrace.md)
- [Version History](store/version-history-2.md)
- [Examples](store/examples.md)
