---
title: "libxml2"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#setup-hook-libxml2"
license: "MIT"
---

# libxml2

Adds every file named `catalog.xml` found under the `xml/dtd` and `xml/xsl` subdirectories of each build input to the `XML_CATALOG_FILES` environment variable.
