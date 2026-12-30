---
title: "Store: Examples"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#examples"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: Examples

## Empty store

```json
{
  "buildTrace": {},
  "config": {
    "store": "/nix/store"
  },
  "contents": {},
  "derivations": {}
}
```

## Store with one file

```json
{
  "buildTrace": {},
  "config": {
    "store": "/nix/store"
  },
  "contents": {
    "5hizn7xyyrhxr0k2magvxl5ccvk0ci9n-my-file": {
      "contents": {
        "contents": "asdf",
        "executable": false,
        "type": "regular"
      },
      "info": {
        "ca": {
          "hash": "sha256-f1eduuSIYC1BofXA1tycF79Ai2NSMJQtUErx5DxLYSU=",
          "method": "nar"
        },
        "deriver": null,
        "narHash": "sha256-f1eduuSIYC1BofXA1tycF79Ai2NSMJQtUErx5DxLYSU=",
        "narSize": 120,
        "references": [],
        "registrationTime": null,
        "signatures": [],
        "storeDir": "/nix/store",
        "ultimate": false,
        "version": 3
      }
    }
  },
  "derivations": {}
}
```

## Store with one derivation

```json
{
  "buildTrace": {},
  "config": {
    "store": "/nix/store"
  },
  "contents": {},
  "derivations": {
    "rlqjbbb65ggcx9hy577hvnn929wz1aj0-foo.drv": {
      "args": [],
      "builder": "",
      "env": {},
      "inputs": {
        "drvs": {},
        "srcs": []
      },
      "name": "foo",
      "outputs": {},
      "system": "",
      "version": 4
    }
  }
}
```
