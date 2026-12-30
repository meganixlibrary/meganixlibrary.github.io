---
title: "MongoDB"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/MongoDB"
license: "MIT"
updated: "2025-12-07"
revision: 28875
categories: ["Server", "Database"]
---

# MongoDB

[MongoDB](https://en.wikipedia.org/wiki/MongoDB) is a NoSQL database program.

## Installation

If no extra configuration is needed, you'll only use the following line to install and enable MongoDB. This will give you a mongodb with ***authentication disabled***, ***listening on* *127.0.0.1*** and the database path to store the data is ***/var/db/mongodb***.

```nix
...
services.mongodb.enable = true;
...
```

> **Warning:** The default `mongodb` package does not provide pre-compiled binaries, and the package will be compiled locally. The alternate package `mongodb-ce` does however. You can configure the mongodb service to use this package with the following:
>
> ```nix
> services.mongodb.package = pkgs.mongodb-ce;
> ```

## Configuration

Here's an example with multiple options. Beware that putting your password in cleartext into the config should not be done. Please check [Comparison of secret managing schemes](Comparison_of_secret_managing_schemes.md) for that matter.

```nix
services.mongodb = {
  enable = true;
  package = pkgs.mongodb-7_0;
  enableAuth = true;
  initialRootPasswordFile = /path/to/secure/passwordFile;
  bind_ip = "10.5.0.2";
};
```
