---
title: "Derivation Options"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/derivation/options.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Derivation > Derivation Options"
---

# Derivation Options

**Title:** Derivation Options

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** JSON representation of Nix's `DerivationOptions` type.

This schema describes various build-time options and constraints that can be specified for a derivation.

> **Warning:** This JSON format is currently [**experimental**](../../../development/experimental-features.md#nix-command) and subject to change.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [outputChecks](#1-property-outputchecks) | Combination | No | Output Check |
| \+ [unsafeDiscardReferences](#2-property-unsafediscardreferences) | object | No | Unsafe Discard References |
| \+ [passAsFile](#3-property-passasfile) | array of string | No | Pass As File |
| \+ [exportReferencesGraph](#4-property-exportreferencesgraph) | object | No | Export References Graph |
| \+ [additionalSandboxProfile](#5-property-additionalsandboxprofile) | string | No | Additional Sandbox Profile |
| \+ [noChroot](#6-property-nochroot) | boolean | No | No Chroot |
| \+ [impureHostDeps](#7-property-impurehostdeps) | array of string | No | Impure Host Dependencies |
| \+ [impureEnvVars](#8-property-impureenvvars) | array of string | No | Impure Environment Variables |
| \+ [allowLocalNetworking](#9-property-allowlocalnetworking) | boolean | No | Allow Local Networking |
| \+ [requiredSystemFeatures](#10-property-requiredsystemfeatures) | array of string | No | Required System Features |
| \+ [preferLocalBuild](#11-property-preferlocalbuild) | boolean | No | Prefer Local Build |
| \+ [allowSubstitutes](#12-property-allowsubstitutes) | boolean | No | Allow Substitutes |

## 1. Property `outputChecks`

**Title:** Output Check

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |

**Description:** Constraints on what the derivation's outputs can and cannot reference. Can either apply to all outputs or be specified per output.

| One of(Option)                                  |
|-------------------------------------------------|
| [Output Checks For All Outputs](#11-property-output-checks-for-all-outputs) |
| [Output Checks Per Output](#12-property-output-checks-per-output)      |

### 1.1. Property `Output Checks For All Outputs`

**Title:** Output Checks For All Outputs

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** Output checks that apply to all outputs of the derivation.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [forAllOutputs](#111-property-foralloutputs) | object | No | Output Check Specification |

#### 1.1.1. Property `forAllOutputs`

**Title:** Output Check Specification

|                           |                           |
|---------------------------|---------------------------|
| **Type**                  | `object`                  |
| **Required**              | Yes                       |
| **Additional properties** | Not allowed               |
| **Defined in**            | #/\$defs/outputCheckSpec |

**Description:** Constraints on what a specific output can reference.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [ignoreSelfRefs](#1111-property-ignoreselfrefs) | boolean | No | Ignore Self References |
| \+ [maxSize](#1112-property-maxsize) | integer or null | No | Maximum Size |
| \+ [maxClosureSize](#1113-property-maxclosuresize) | integer or null | No | Maximum Closure Size |
| \+ [allowedReferences](#1114-property-allowedreferences) | Combination | No | Allowed References |
| \+ [allowedRequisites](#1115-property-allowedrequisites) | Combination | No | Allowed Requisites |
| \+ [disallowedReferences](#1116-property-disallowedreferences) | array | No | Disallowed References |
| \+ [disallowedRequisites](#1117-property-disallowedrequisites) | array | No | Disallowed Requisites |

##### 1.1.1.1. Property `ignoreSelfRefs`

**Title:** Ignore Self References

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether references from this output to itself should be ignored when checking references.

##### 1.1.1.2. Property `maxSize`

**Title:** Maximum Size

|              |                   |
|--------------|-------------------|
| **Type**     | `integer or null` |
| **Required** | Yes               |

**Description:** Maximum allowed size of this output in bytes, or null for no limit.

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

##### 1.1.1.3. Property `maxClosureSize`

**Title:** Maximum Closure Size

|              |                   |
|--------------|-------------------|
| **Type**     | `integer or null` |
| **Required** | Yes               |

**Description:** Maximum allowed size of this output's closure in bytes, or null for no limit.

| Restrictions |     |
|--------------|-----|
| **Minimum**  | ≥ 0 |

##### 1.1.1.4. Property `allowedReferences`

**Title:** Allowed References

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |

**Description:** If set, the output can only reference paths in this list. If null, no restrictions apply.

| One of(Option)           |
|--------------------------|
| [item 0](#11141-property-item-0) |
| [item 1](#11142-property-item-1) |

###### 1.1.1.4.1. Property `item 0`

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | No      |

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|---------------------------------|-------------|
| [drvRef](#111411-drvref)        | \-          |

###### 1.1.1.4.1.1. drvRef

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Defined in**            | #/\$defs/drvRef |

| Any of(Option)                                        |
|-------------------------------------------------------|
| [Current derivation Output Reference](#1114111-property-current-derivation-output-reference) |
| [Deriving Path](#1114112-property-deriving-path)                       |

###### 1.1.1.4.1.1.1. Property `Current derivation Output Reference`

**Title:** Current derivation Output Reference

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** A reference to a specific output of the current derivation.

| Property                     | Type   | Pattern | Title/Description |
|------------------------------|--------|---------|-------------------|
| \+ [drvPath](#11141111-property-drvpath) | const  | No      | This derivation   |
| \+ [output](#11141112-property-output)  | string | No      | Output Name       |

###### 1.1.1.4.1.1.1.1. Property `drvPath`

**Title:** This derivation

|              |         |
|--------------|---------|
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** Won't be confused for a deriving path

Specific value: `"self"`

###### 1.1.1.4.1.1.1.2. Property `output`

**Title:** Output Name

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The name of the output being referenced.

###### 1.1.1.4.1.1.2. Property `Deriving Path`

**Title:** Deriving Path

|                           |                       |
|---------------------------|-----------------------|
| **Type**                  | `combining`           |
| **Required**              | No                    |
| **Additional properties** | Any type allowed      |
| **Defined in**            | deriving-path-v1.yaml |

**Description:** This schema describes the JSON representation of Nix's [Deriving Path](../../../store/derivation/index.md#deriving-path).

| One of(Option)             |
|----------------------------|
| [Constant](#11141121-property-constant) |
| [Output](#11141122-property-output)   |

###### 1.1.1.4.1.1.2.1. Property `Constant`

**Title:** Constant

|                |                    |
|----------------|--------------------|
| **Type**       | `string`           |
| **Required**   | No                 |
| **Defined in** | store-path-v1.yaml |

**Description:** See [Constant](../../../store/derivation/index.md#deriving-path) deriving path.

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

###### 1.1.1.4.1.1.2.2. Property `Output`

**Title:** Output

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** See [Output](../../../store/derivation/index.md#deriving-path) deriving path.

| Property | Type | Pattern | Title/Description |
|----|----|----|----|
| \+ [drvPath](#111411221-property-drvpath) | object | No | Deriving Path |
| \+ [output](#111411222-property-output) | string | No | The name of an output produced by that derivation (e.g. "out", "doc", etc.). |

###### 1.1.1.4.1.1.2.2.1. Property `drvPath`

**Title:** Deriving Path

|                           |                                 |
|---------------------------|---------------------------------|
| **Type**                  | `combining`                     |
| **Required**              | Yes                             |
| **Additional properties** | Any type allowed                |
| **Same definition as**    | [Deriving Path](#1114112-property-deriving-path) |

**Description:** A deriving path to a [Derivation](../../../store/derivation/index.md#store-derivation), whose output is being referred to.

###### 1.1.1.4.1.1.2.2.2. Property `output`

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The name of an output produced by that derivation (e.g. "out", "doc", etc.).

###### 1.1.1.4.2. Property `item 1`

|              |        |
|--------------|--------|
| **Type**     | `null` |
| **Required** | No     |

##### 1.1.1.5. Property `allowedRequisites`

**Title:** Allowed Requisites

|                           |                  |
|---------------------------|------------------|
| **Type**                  | `combining`      |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |

**Description:** If set, the output's closure can only contain paths in this list. If null, no restrictions apply.

| One of(Option)           |
|--------------------------|
| [item 0](#11151-property-item-0) |
| [item 1](#11152-property-item-1) |

###### 1.1.1.5.1. Property `item 0`

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | No      |

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|---------------------------------|-------------|
| [drvRef](#111511-drvref)        | \-          |

###### 1.1.1.5.1.1. drvRef

|  |  |
|----|----|
| **Type** | `combining` |
| **Required** | No |
| **Additional properties** | Any type allowed |
| **Same definition as** | [outputChecks_oneOf_i0_forAllOutputs_allowedReferences_oneOf_i0_items](#111411-drvref) |

###### 1.1.1.5.2. Property `item 1`

|              |        |
|--------------|--------|
| **Type**     | `null` |
| **Required** | No     |

##### 1.1.1.6. Property `disallowedReferences`

**Title:** Disallowed References

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** The output must not reference any paths in this list.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|---------------------------------|-------------|
| [drvRef](#11161-drvref)        | \-          |

###### 1.1.1.6.1. drvRef

|  |  |
|----|----|
| **Type** | `combining` |
| **Required** | No |
| **Additional properties** | Any type allowed |
| **Same definition as** | [outputChecks_oneOf_i0_forAllOutputs_allowedReferences_oneOf_i0_items](#111411-drvref) |

##### 1.1.1.7. Property `disallowedRequisites`

**Title:** Disallowed Requisites

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** The output's closure must not contain any paths in this list.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|---------------------------------|-------------|
| [drvRef](#11171-drvref)        | \-          |

###### 1.1.1.7.1. drvRef

|  |  |
|----|----|
| **Type** | `combining` |
| **Required** | No |
| **Additional properties** | Any type allowed |
| **Same definition as** | [outputChecks_oneOf_i0_forAllOutputs_allowedReferences_oneOf_i0_items](#111411-drvref) |

### 1.2. Property `Output Checks Per Output`

**Title:** Output Checks Per Output

|                           |             |
|---------------------------|-------------|
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** Output checks specified individually for each output.

| Property                       | Type   | Pattern | Title/Description |
|--------------------------------|--------|---------|-------------------|
| \+ [perOutput](#121-property-peroutput) | object | No      | \-                |

#### 1.2.1. Property `perOutput`

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](#1211-property-output-check-specification) |

| Property              | Type   | Pattern | Title/Description          |
|-----------------------|--------|---------|----------------------------|
| \- [](#1211-property-output-check-specification) | object | No      | Output Check Specification |

##### 1.2.1.1. Property `Output Check Specification`

**Title:** Output Check Specification

|                           |                                 |
|---------------------------|---------------------------------|
| **Type**                  | `object`                        |
| **Required**              | No                              |
| **Additional properties** | Not allowed                     |
| **Same definition as**    | [forAllOutputs](#111-property-foralloutputs) |

**Description:** Constraints on what a specific output can reference.

## 2. Property `unsafeDiscardReferences`

**Title:** Unsafe Discard References

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](#21-property-additionalproperties) |

**Description:** A map specifying which references should be unsafely discarded from each output. This is generally not recommended and requires special permissions.

| Property              | Type            | Pattern | Title/Description |
|-----------------------|-----------------|---------|-------------------|
| \- [](#21-property-additionalproperties) | array of string | No      | \-                |

### 2.1. Property `additionalProperties`

|              |                   |
|--------------|-------------------|
| **Type**     | `array of string` |
| **Required** | No                |

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be              | Description |
|----------------------------------------------|-------------|
| [additionalProperties items](#211-additionalproperties-items) | \-          |

#### 2.1.1. additionalProperties items

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

## 3. Property `passAsFile`

**Title:** Pass As File

|              |                   |
|--------------|-------------------|
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** List of environment variable names whose values should be passed as files rather than directly.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be    | Description |
|------------------------------------|-------------|
| [passAsFile items](#31-passasfile-items) | \-          |

### 3.1. passAsFile items

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

## 4. Property `exportReferencesGraph`

**Title:** Export References Graph

|  |  |
|----|----|
| **Type** | `object` |
| **Required** | Yes |
| **Additional properties** | [Each additional property must conform to the schema](#41-property-additionalproperties) |

**Description:** Specify paths whose references graph should be exported to files.

| Property              | Type  | Pattern | Title/Description |
|-----------------------|-------|---------|-------------------|
| \- [](#41-property-additionalproperties) | array | No      | \-                |

### 4.1. Property `additionalProperties`

|              |         |
|--------------|---------|
| **Type**     | `array` |
| **Required** | No      |

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
|----|----|
| [Deriving Path](#411-deriving-path) | This schema describes the JSON representation of Nix's [Deriving Path](../../../store/derivation/index.md#deriving-path). |

#### 4.1.1. Deriving Path

**Title:** Deriving Path

|                           |                                 |
|---------------------------|---------------------------------|
| **Type**                  | `combining`                     |
| **Required**              | No                              |
| **Additional properties** | Any type allowed                |
| **Same definition as**    | [Deriving Path](#1114112-property-deriving-path) |

**Description:** This schema describes the JSON representation of Nix's [Deriving Path](../../../store/derivation/index.md#deriving-path).

## 5. Property `additionalSandboxProfile`

**Title:** Additional Sandbox Profile

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** Additional sandbox profile directives (macOS specific).

## 6. Property `noChroot`

**Title:** No Chroot

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether to disable the build sandbox, if allowed.

## 7. Property `impureHostDeps`

**Title:** Impure Host Dependencies

|              |                   |
|--------------|-------------------|
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** List of host paths that the build can access.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be        | Description |
|----------------------------------------|-------------|
| [impureHostDeps items](#71-impurehostdeps-items) | \-          |

### 7.1. impureHostDeps items

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

## 8. Property `impureEnvVars`

**Title:** Impure Environment Variables

|              |                   |
|--------------|-------------------|
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** List of environment variable names that should be passed through to the build from the calling environment.

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be       | Description |
|---------------------------------------|-------------|
| [impureEnvVars items](#81-impureenvvars-items) | \-          |

### 8.1. impureEnvVars items

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

## 9. Property `allowLocalNetworking`

**Title:** Allow Local Networking

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether the build should have access to local network (macOS specific).

## 10. Property `requiredSystemFeatures`

**Title:** Required System Features

|              |                   |
|--------------|-------------------|
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** List of system features required to build this derivation (e.g., "kvm", "nixos-test").

|                      | Array restrictions |
|----------------------|--------------------|
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                | Description |
|------------------------------------------------|-------------|
| [requiredSystemFeatures items](#101-requiredsystemfeatures-items) | \-          |

### 10.1. requiredSystemFeatures items

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

## 11. Property `preferLocalBuild`

**Title:** Prefer Local Build

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether this derivation should preferably be built locally rather than its outputs substituted.

## 12. Property `allowSubstitutes`

**Title:** Allow Substitutes

|              |           |
|--------------|-----------|
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether substituting from other stores should be allowed for this derivation's outputs.

------------------------------------------------------------------------

## Examples

### Input-addressed derivations

#### Default options

```json
{
  "additionalSandboxProfile": "",
  "allowLocalNetworking": false,
  "allowSubstitutes": true,
  "exportReferencesGraph": {},
  "impureEnvVars": [],
  "impureHostDeps": [],
  "noChroot": false,
  "outputChecks": {
    "forAllOutputs": {
      "allowedReferences": null,
      "allowedRequisites": null,
      "disallowedReferences": [],
      "disallowedRequisites": [],
      "ignoreSelfRefs": true,
      "maxClosureSize": null,
      "maxSize": null
    }
  },
  "passAsFile": [],
  "preferLocalBuild": false,
  "requiredSystemFeatures": [],
  "unsafeDiscardReferences": {}
}
```

#### All options set

```json
{
  "additionalSandboxProfile": "sandcastle",
  "allowLocalNetworking": true,
  "allowSubstitutes": false,
  "exportReferencesGraph": {
    "refs1": [
      "p0hax2lzvjpfc2gwkk62xdglz0fcqfzn-foo"
    ],
    "refs2": [
      "vj2i49jm2868j2fmqvxm70vlzmzvgv14-bar.drv"
    ]
  },
  "impureEnvVars": [
    "UNICORN"
  ],
  "impureHostDeps": [
    "/usr/bin/ditto"
  ],
  "noChroot": true,
  "outputChecks": {
    "forAllOutputs": {
      "allowedReferences": [
        "p0hax2lzvjpfc2gwkk62xdglz0fcqfzn-foo"
      ],
      "allowedRequisites": [
        {
          "drvPath": "self",
          "output": "bin"
        },
        "z0rjzy29v9k5qa4nqpykrbzirj7sd43v-foo-dev"
      ],
      "disallowedReferences": [
        {
          "drvPath": "self",
          "output": "dev"
        },
        "r5cff30838majxk5mp3ip2diffi8vpaj-bar"
      ],
      "disallowedRequisites": [
        "9b61w26b4avv870dw0ymb6rw4r1hzpws-bar-dev"
      ],
      "ignoreSelfRefs": true,
      "maxClosureSize": null,
      "maxSize": null
    }
  },
  "passAsFile": [],
  "preferLocalBuild": true,
  "requiredSystemFeatures": [
    "rainbow",
    "uid-range"
  ],
  "unsafeDiscardReferences": {}
}
```

#### Default options (structured attributes)

```json
{
  "additionalSandboxProfile": "",
  "allowLocalNetworking": false,
  "allowSubstitutes": true,
  "exportReferencesGraph": {},
  "impureEnvVars": [],
  "impureHostDeps": [],
  "noChroot": false,
  "outputChecks": {
    "perOutput": {}
  },
  "passAsFile": [],
  "preferLocalBuild": false,
  "requiredSystemFeatures": [],
  "unsafeDiscardReferences": {}
}
```

#### All options set (structured attributes)

```json
{
  "additionalSandboxProfile": "sandcastle",
  "allowLocalNetworking": true,
  "allowSubstitutes": false,
  "exportReferencesGraph": {
    "refs1": [
      "p0hax2lzvjpfc2gwkk62xdglz0fcqfzn-foo"
    ],
    "refs2": [
      "vj2i49jm2868j2fmqvxm70vlzmzvgv14-bar.drv"
    ]
  },
  "impureEnvVars": [
    "UNICORN"
  ],
  "impureHostDeps": [
    "/usr/bin/ditto"
  ],
  "noChroot": true,
  "outputChecks": {
    "perOutput": {
      "bin": {
        "allowedReferences": null,
        "allowedRequisites": null,
        "disallowedReferences": [
          {
            "drvPath": "self",
            "output": "dev"
          },
          "r5cff30838majxk5mp3ip2diffi8vpaj-bar"
        ],
        "disallowedRequisites": [
          "9b61w26b4avv870dw0ymb6rw4r1hzpws-bar-dev"
        ],
        "ignoreSelfRefs": false,
        "maxClosureSize": null,
        "maxSize": null
      },
      "dev": {
        "allowedReferences": null,
        "allowedRequisites": null,
        "disallowedReferences": [],
        "disallowedRequisites": [],
        "ignoreSelfRefs": false,
        "maxClosureSize": 5909,
        "maxSize": 789
      },
      "out": {
        "allowedReferences": [
          "p0hax2lzvjpfc2gwkk62xdglz0fcqfzn-foo"
        ],
        "allowedRequisites": [
          {
            "drvPath": "self",
            "output": "bin"
          },
          "z0rjzy29v9k5qa4nqpykrbzirj7sd43v-foo-dev"
        ],
        "disallowedReferences": [],
        "disallowedRequisites": [],
        "ignoreSelfRefs": false,
        "maxClosureSize": null,
        "maxSize": null
      }
    }
  },
  "passAsFile": [],
  "preferLocalBuild": true,
  "requiredSystemFeatures": [
    "rainbow",
    "uid-range"
  ],
  "unsafeDiscardReferences": {}
}
```

### Content-addressed derivations

#### All options set

```json
{
  "additionalSandboxProfile": "sandcastle",
  "allowLocalNetworking": true,
  "allowSubstitutes": false,
  "exportReferencesGraph": {
    "refs1": [
      {
        "drvPath": "j56sf12rxpcv5swr14vsjn5cwm6bj03h-foo.drv",
        "output": "out"
      }
    ],
    "refs2": [
      "qnml92yh97a6fbrs2m5qg5cqlc8vni58-bar.drv"
    ]
  },
  "impureEnvVars": [
    "UNICORN"
  ],
  "impureHostDeps": [
    "/usr/bin/ditto"
  ],
  "noChroot": true,
  "outputChecks": {
    "forAllOutputs": {
      "allowedReferences": [
        {
          "drvPath": "j56sf12rxpcv5swr14vsjn5cwm6bj03h-foo.drv",
          "output": "out"
        }
      ],
      "allowedRequisites": [
        {
          "drvPath": "self",
          "output": "bin"
        },
        {
          "drvPath": "j56sf12rxpcv5swr14vsjn5cwm6bj03h-foo.drv",
          "output": "dev"
        }
      ],
      "disallowedReferences": [
        {
          "drvPath": "self",
          "output": "dev"
        },
        {
          "drvPath": "qnml92yh97a6fbrs2m5qg5cqlc8vni58-bar.drv",
          "output": "out"
        }
      ],
      "disallowedRequisites": [
        {
          "drvPath": "qnml92yh97a6fbrs2m5qg5cqlc8vni58-bar.drv",
          "output": "dev"
        }
      ],
      "ignoreSelfRefs": true,
      "maxClosureSize": null,
      "maxSize": null
    }
  },
  "passAsFile": [],
  "preferLocalBuild": true,
  "requiredSystemFeatures": [
    "rainbow",
    "uid-range"
  ],
  "unsafeDiscardReferences": {}
}
```

#### All options set (structured attributes)

```json
{
  "additionalSandboxProfile": "sandcastle",
  "allowLocalNetworking": true,
  "allowSubstitutes": false,
  "exportReferencesGraph": {
    "refs1": [
      {
        "drvPath": "j56sf12rxpcv5swr14vsjn5cwm6bj03h-foo.drv",
        "output": "out"
      }
    ],
    "refs2": [
      "qnml92yh97a6fbrs2m5qg5cqlc8vni58-bar.drv"
    ]
  },
  "impureEnvVars": [
    "UNICORN"
  ],
  "impureHostDeps": [
    "/usr/bin/ditto"
  ],
  "noChroot": true,
  "outputChecks": {
    "perOutput": {
      "bin": {
        "allowedReferences": null,
        "allowedRequisites": null,
        "disallowedReferences": [
          {
            "drvPath": "self",
            "output": "dev"
          },
          {
            "drvPath": "qnml92yh97a6fbrs2m5qg5cqlc8vni58-bar.drv",
            "output": "out"
          }
        ],
        "disallowedRequisites": [
          {
            "drvPath": "qnml92yh97a6fbrs2m5qg5cqlc8vni58-bar.drv",
            "output": "dev"
          }
        ],
        "ignoreSelfRefs": false,
        "maxClosureSize": null,
        "maxSize": null
      },
      "dev": {
        "allowedReferences": null,
        "allowedRequisites": null,
        "disallowedReferences": [],
        "disallowedRequisites": [],
        "ignoreSelfRefs": false,
        "maxClosureSize": 5909,
        "maxSize": 789
      },
      "out": {
        "allowedReferences": [
          {
            "drvPath": "j56sf12rxpcv5swr14vsjn5cwm6bj03h-foo.drv",
            "output": "out"
          }
        ],
        "allowedRequisites": [
          {
            "drvPath": "self",
            "output": "bin"
          },
          {
            "drvPath": "j56sf12rxpcv5swr14vsjn5cwm6bj03h-foo.drv",
            "output": "dev"
          }
        ],
        "disallowedReferences": [],
        "disallowedRequisites": [],
        "ignoreSelfRefs": false,
        "maxClosureSize": null,
        "maxSize": null
      }
    }
  },
  "passAsFile": [],
  "preferLocalBuild": true,
  "requiredSystemFeatures": [
    "rainbow",
    "uid-range"
  ],
  "unsafeDiscardReferences": {}
}
```
