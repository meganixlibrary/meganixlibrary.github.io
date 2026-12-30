---
title: "systemd.unit(5): String Escaping for Inclusion in Unit Names"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.unit.html#String%20Escaping%20for%20Inclusion%20in%20Unit%20Names"
license: "LGPL-2.1-or-later"
summary: "Unit configuration"
part_of: "systemd.unit.5.md"
---

# systemd.unit(5): String Escaping for Inclusion in Unit Names

Sometimes it is useful to convert arbitrary strings into unit names. To facilitate this, a method of string escaping is used, in order to map strings containing arbitrary byte values (except `NUL`) into valid unit names and their restricted character set. A common special case are unit names that reflect paths to objects in the file system hierarchy. Example: a device unit `dev-sda.device` refers to a device with the device node `/dev/sda` in the file system.

The escaping algorithm operates as follows: given a string, any `/` character is replaced by `-`, and all other characters which are not ASCII alphanumerics, `:`, `_` or `.` are replaced by C-style `\x2d` escapes. In addition, `.` is replaced with such a C-style escape when it would appear as the first character in the escaped string.

When the input qualifies as absolute file system path, this algorithm is extended slightly: the path to the root directory `/` is encoded as single dash `-`. In addition, any leading, trailing or duplicate `/` characters are removed from the string before transformation. Example: `/foo//bar/baz/` becomes `foo-bar-baz`.

This escaping is fully reversible, as long as it is known whether the escaped string was a path (the unescaping results are different for paths and non-path strings). The [systemd-escape(1)](../systemd-escape.1.md) command may be used to apply and reverse escaping on arbitrary strings. Use `systemd-escape --path` to escape path strings, and `systemd-escape` without `--path` otherwise.
