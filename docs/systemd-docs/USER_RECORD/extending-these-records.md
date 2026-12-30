---
title: "JSON User Records: Extending These Records"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#extending-these-records"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: Extending These Records

User records following this specifications are supposed to be extendable for various applications. In general, subsystems are free to introduce their own keys, as long as:

- Care should be taken to place the keys in the right section, i.e. the most appropriate for the data field.

- Care should be taken to avoid namespace clashes. Please prefix your fields with a short identifier of your project to avoid ambiguities and incompatibilities.

- This specification is supposed to be a living specification. If you need additional fields, please consider submitting them upstream for inclusion in this specification. If they are reasonably universally useful, it would be best to list them here.
