---
title: "File System Object"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/file-system-object.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > File System Object"
---

# File System Object

**Title:** File System Object

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

**Description:** This schema describes the JSON representation of Nix's [File System Object](../../store/file-system-object.md).

The schema is recursive because file system objects contain other file system objects.

| Property                 | Type             | Pattern | Title/Description |
|--------------------------|------------------|---------|-------------------|
| \+ [type](#4-property-type) | enum (of string) | No      | \-                |

| Any of(Option)                 |
|--------------------------------|
| [Regular File](#1-property-regular-file)  |
| [Directory](#2-property-directory)     |
| [Symbolic Link](#3-property-symbolic-link) |

## 1. Property `Regular File`

**Title:** Regular File

|                           |                |
|---------------------------|----------------|
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | In this schema |

**Description:** See [Regular File](../../store/file-system-object.md#file-system-object) in the manual for details.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \- [type](#11-property-type) | const | No | \- |
| \+ [contents](#12-property-contents) | string | No | File contents |
| \- [executable](#13-property-executable) | boolean | No | Whether the file is executable. |

### 1.1. Property `type`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `"regular"`

### 1.2. Property `contents`

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** File contents

### 1.3. Property `executable`

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

**Description:** Whether the file is executable.

## 2. Property `Directory`

**Title:** Directory

|                           |                |
|---------------------------|----------------|
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | In this schema |

**Description:** See [Directory](../../store/file-system-object.md#file-system-object) in the manual for details.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \- [type](#21-property-type) | const | No | \- |
| \+ [entries](#22-property-entries) | object | No | Map of names to nested file system objects (for type=directory) |

### 2.1. Property `type`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `"directory"`

### 2.2. Property `entries`

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](#221-property-file-system-object) |

**Description:** Map of names to nested file system objects (for type=directory)

| Property              | Type   | Pattern | Title/Description  |
|-----------------------|--------|---------|--------------------|
| \- [](#221-property-file-system-object) | object | No      | File System Object |

#### 2.2.1. Property `File System Object`

**Title:** File System Object

|                           |                                      |
|---------------------------|--------------------------------------|
| **Type**                  | `combining`                          |
| **Required**              | No                                   |
| **Additional properties** | Any type allowed                     |
| **Same definition as**    | [File System Object](file-system-object.md) |

**Description:** This schema describes the JSON representation of Nix's [File System Object](../../store/file-system-object.md).

The schema is recursive because file system objects contain other file system objects.

## 3. Property `Symbolic Link`

**Title:** Symbolic Link

|                           |                |
|---------------------------|----------------|
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | In this schema |

**Description:** See [Symbolic Link](../../store/file-system-object.md#file-system-object) in the manual for details.

| Property                    | Type   | Pattern | Title/Description           |
|-----------------------------|--------|---------|-----------------------------|
| \- [type](#31-property-type)   | const  | No      | \-                          |
| \+ [target](#32-property-target) | string | No      | Target path of the symlink. |

### 3.1. Property `type`

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | No      |

Specific value: `"symlink"`

### 3.2. Property `target`

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** Target path of the symlink.

## 4. Property `type`

|              |                    |
|--------------|--------------------|
| **Type**     | `enum (of string)` |
| **Required** | Yes                |

Must be one of:

- "regular"
- "symlink"
- "directory"

------------------------------------------------------------------------

## Examples

### Simple

```json
{
  "contents": "asdf",
  "executable": false,
  "type": "regular"
}
```

### Complex

```json
{
  "entries": {
    "bar": {
      "entries": {
        "baz": {
          "contents": "good day,\n\u0000\n\tworld!",
          "executable": true,
          "type": "regular"
        },
        "quux": {
          "target": "/over/there",
          "type": "symlink"
        }
      },
      "type": "directory"
    },
    "foo": {
      "contents": "hello\n\u0000\n\tworld!",
      "executable": false,
      "type": "regular"
    }
  },
  "type": "directory"
}
```
