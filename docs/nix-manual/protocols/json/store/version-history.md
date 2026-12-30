---
title: "Store: Version History"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#version-history"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: Version History

- Version 1: Colon-separated string in the format `<key-name>:<signature-in-Base64>`

- Version 2: Structured object with `keyName` and `sig` fields

| Property                     | Type   | Pattern | Title/Description |
|------------------------------|--------|---------|-------------------|
| \+ [keyName](version-history.md#2111111-property-keyname) | string | No      | Key Name          |
| \+ [sig](version-history.md#2111112-property-sig)     | string | No      | Signature Data    |

##### 2.1.1.11.1.1. Property `keyName`

**Title:** Key Name

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The name of the key used to produce this signature

##### 2.1.1.11.1.2. Property `sig`

**Title:** Signature Data

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The raw signature bytes, Base64-encoded

#### 2.1.1.12. Property `closureSize`

**Title:** Closure Size

|              |           |
|--------------|-----------|
| **Type**     | `integer` |
| **Required** | No        |

**Description:** The total size of this store object and every other object in its [closure](../../../glossary.md#closure).

> This field is not stored at all, but computed by traversing the other fields across all the store objects in a closure.

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

### 2.1.2. Property `contents`

**Title:** File System Object Contents

|                           |                              |
|---------------------------|------------------------------|
| **Type**                  | `combining`                  |
| **Required**              | Yes                          |
| **Additional properties** | Any type allowed             |
| **Defined in**            | ./file-system-object-v1.yaml |

**Description:** The actual [file system object](../../../store/file-system-object.md) contents of this store path.

| Property                  | Type             | Pattern | Title/Description |
|---------------------------|------------------|---------|-------------------|
| \+ [type](version-history.md#2124-property-type) | enum (of string) | No      | \-                |

| Any of(Option)                  |
|---------------------------------|
| [Regular File](version-history.md#2121-property-regular-file)  |
| [Directory](version-history.md#2122-property-directory)     |
| [Symbolic Link](version-history.md#2123-property-symbolic-link) |

#### 2.1.2.1. Property `Regular File`

**Title:** Regular File

|                           |                |
|---------------------------|----------------|
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | In this schema |

**Description:** See [Regular File](../../../store/file-system-object.md#file-system-object) in the manual for details.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \- [type](version-history.md#21211-property-type) | const | No | \- |
| \+ [contents](version-history.md#21212-property-contents) | string | No | File contents |
| \- [executable](version-history.md#21213-property-executable) | boolean | No | Whether the file is executable. |

##### 2.1.2.1.1. Property `type`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `"regular"`

##### 2.1.2.1.2. Property `contents`

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** File contents

##### 2.1.2.1.3. Property `executable`

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

**Description:** Whether the file is executable.

#### 2.1.2.2. Property `Directory`

**Title:** Directory

|                           |                |
|---------------------------|----------------|
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | In this schema |

**Description:** See [Directory](../../../store/file-system-object.md#file-system-object) in the manual for details.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \- [type](version-history.md#21221-property-type) | const | No | \- |
| \+ [entries](version-history.md#21222-property-entries) | object | No | Map of names to nested file system objects (for type=directory) |

##### 2.1.2.2.1. Property `type`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `"directory"`

##### 2.1.2.2.2. Property `entries`

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](version-history.md#212221-property-file-system-object) |

**Description:** Map of names to nested file system objects (for type=directory)

| Property              | Type   | Pattern | Title/Description  |
|-----------------------|--------|---------|--------------------|
| \- [](version-history.md#212221-property-file-system-object) | object | No      | File System Object |

##### 2.1.2.2.2.1. Property `File System Object`

**Title:** File System Object

|                           |                            |
|---------------------------|----------------------------|
| **Type**                  | `combining`                |
| **Required**              | No                         |
| **Additional properties** | Any type allowed           |
| **Same definition as**    | [contents](version-history.md#212-property-contents) |

**Description:** This schema describes the JSON representation of Nix's [File System Object](../../../store/file-system-object.md).

The schema is recursive because file system objects contain other file system objects.

#### 2.1.2.3. Property `Symbolic Link`

**Title:** Symbolic Link

|                           |                |
|---------------------------|----------------|
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | In this schema |

**Description:** See [Symbolic Link](../../../store/file-system-object.md#file-system-object) in the manual for details.

| Property                    | Type   | Pattern | Title/Description           |
|-----------------------------|--------|---------|-----------------------------|
| \- [type](version-history.md#21231-property-type)   | const  | No      | \-                          |
| \+ [target](version-history.md#21232-property-target) | string | No      | Target path of the symlink. |

##### 2.1.2.3.1. Property `type`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `"symlink"`

##### 2.1.2.3.2. Property `target`

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** Target path of the symlink.

#### 2.1.2.4. Property `type`

|              |                    |
|--------------|--------------------|
| **Type**     | `enum (of string)` |
| **Required** | Yes                |

Must be one of:

- "regular"
- "symlink"
- "directory"
