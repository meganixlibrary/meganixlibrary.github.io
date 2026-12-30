---
title: "Neo4j"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Neo4j"
license: "MIT"
updated: "2026-03-03"
revision: 30185
---

# Neo4j

> **This article or section needs to be expanded.**

[Neo4j](https://neo4j.com/) is a graph database implemented in [Java](Java.md).

## NixOS

### Example configuration for local development with out SSL certs

```nixos
services.neo4j= {
  enable = true;
  bolt = {
    tlsLevel = "DISABLED";
  };
  https = {
    enable = false;
  };
};
```

### Setting the initial password

```bash
sudo su
export NEO4J_HOME=/var/lib/neo4j/
neo4j-admin dbms set-initial-password mySuperSecretPassword
```

Logging in using `cypher-shell` should now function.
