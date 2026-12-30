---
title: "JSON User Records: Why JSON?"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#why-json"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: Why JSON?

JSON is nicely extensible and widely used. In particular it's easy to synthesize and process with numerous programming languages. It's particularly popular in the web communities, which hopefully should make it easy to link user credential data from the web and from local systems more closely together.

Please note that this specification assumes that JSON numbers may cover the full integer range of -2^63 … 2^64-1 without loss of precision (i.e. INT64_MIN … UINT64_MAX). Please read, write and process user records as defined by this specification only with JSON implementations that provide this number range.
