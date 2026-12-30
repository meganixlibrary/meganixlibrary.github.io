---
title: "Store: 1. Property config"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#1-property-config"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: 1. Property config

**Title:** Store Configuration

|                           |                       |
|---------------------------|-----------------------|
| **Type**                  | `object`              |
| **Required**              | Yes                   |
| **Additional properties** | Not allowed           |
| **Defined in**            | #/\$defs/storeConfig |

**Description:** Configuration for the store, including the store directory path.

| Property                  | Type   | Pattern | Title/Description |
|---------------------------|--------|---------|-------------------|
| \+ [store](1-property-config.md#11-property-store) | string | No      | Store Directory   |

## 1.1. Property `store`

**Title:** Store Directory

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The store directory path (e.g., `/nix/store`).
