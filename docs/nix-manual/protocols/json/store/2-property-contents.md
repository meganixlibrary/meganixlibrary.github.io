---
title: "Store: 2. Property contents"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#2-property-contents"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: 2. Property contents

**Title:** Store Objects

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | Yes         |
| **Additional properties** | Not allowed |

**Description:** Map of [store path](../../../store/store-path.md) base names to [store objects](../../../store/store-object.md).

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \- [^\[0123456789abcdfghijklmnpqrsvwxyz\]{32}-.+\$](2-property-contents.md#21-pattern-property-store-object) | object | Yes | Store Object |

## 2.1. Pattern Property `Store Object`

> All properties whose name matches the regular expression `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` ([Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24)) must respect the following conditions

**Title:** Store Object

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

| Property                      | Type   | Pattern | Title/Description           |
|-------------------------------|--------|---------|-----------------------------|
| \+ [info](2-property-contents.md#211-property-info)     | object | No      | Store Object Info           |
| \+ [contents](version-history.md#212-property-contents) | object | No      | File System Object Contents |

### 2.1.1. Property `info`

**Title:** Store Object Info

|                           |                                            |
|---------------------------|--------------------------------------------|
| **Type**                  | `object`                                   |
| **Required**              | Yes                                        |
| **Additional properties** | Not allowed                                |
| **Defined in**            | ./store-object-info-v3.yaml#/\$defs/impure |

**Description:** Metadata about the [store object](../../../store/store-object.md) including hash, size, references, etc.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [version](2-property-contents.md#2111-property-version) | const | No | Format version (must be 3) |
| \- [path](2-property-contents.md#2112-property-path) | string | No | Store Path |
| \+ [narHash](2-property-contents.md#2113-property-narhash) | string | No | NAR Hash |
| \+ [narSize](2-property-contents.md#2114-property-narsize) | integer | No | NAR Size |
| \+ [references](2-property-contents.md#2115-property-references) | array | No | References |
| \+ [ca](structure.md#2116-property-ca) | object | No | Content Address |
| \+ [storeDir](structure.md#2117-property-storedir) | string | No | Store Directory |
| \+ [deriver](structure.md#2118-property-deriver) | Combination | No | Deriver |
| \+ [registrationTime](structure-2.md#2119-property-registrationtime) | integer or null | No | Registration Time |
| \+ [ultimate](structure-2.md#21110-property-ultimate) | boolean | No | Ultimate |
| \+ [signatures](structure-2.md#21111-property-signatures) | array | No | Signatures |
| \- [closureSize](version-history.md#21112-property-closuresize) | integer | No | Closure Size |

#### 2.1.1.1. Property `version`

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

#### 2.1.1.2. Property `path`

**Title:** Store Path

|                |                                |
|----------------|--------------------------------|
| **Type**       | `string`                       |
| **Required**   | No                             |
| **Defined in** | #/\$defs/base/properties/path |

**Description:** [Store path](../../../store/store-path.md) to the given store object.

Note: This field may not be present in all contexts, such as when the path is used as the key and the the store object info the value in map.

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

#### 2.1.1.3. Property `narHash`

**Title:** NAR Hash

|                |                                   |
|----------------|-----------------------------------|
| **Type**       | `string`                          |
| **Required**   | Yes                               |
| **Defined in** | #/\$defs/base/properties/narHash |

**Description:** Hash of the [file system object](../../../store/file-system-object.md) part of the store object when serialized as a [Nix Archive](../../../store/file-system-object/content-address.md#nix-archive-nar).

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

#### 2.1.1.4. Property `narSize`

**Title:** NAR Size

|                |                                   |
|----------------|-----------------------------------|
| **Type**       | `integer`                         |
| **Required**   | Yes                               |
| **Defined in** | #/\$defs/base/properties/narSize |

**Description:** Size of the [file system object](../../../store/file-system-object.md) part of the store object when serialized as a [Nix Archive](../../../store/file-system-object/content-address.md#nix-archive-nar).

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

#### 2.1.1.5. Property `references`

**Title:** References

|                |                                      |
|----------------|--------------------------------------|
| **Type**       | `array`                              |
| **Required**   | Yes                                  |
| **Defined in** | #/\$defs/base/properties/references |

**Description:** An array of [store paths](../../../store/store-path.md), possibly including this one.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Store Path](2-property-contents.md#21151-store-path) | A [store path](../../../store/store-path.md) identifying a store object. ... |

##### 2.1.1.5.1. Store Path

**Title:** Store Path

|                        |                        |
|------------------------|------------------------|
| **Type**               | `string`               |
| **Required**           | No                     |
| **Same definition as** | [path](2-property-contents.md#2112-property-path) |

**Description:** A [store path](../../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.
