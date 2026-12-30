---
title: "systemd-analyze(1): Exit status"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-analyze.html#Exit%20status"
license: "LGPL-2.1-or-later"
summary: "Analyze and debug system manager"
part_of: "systemd-analyze.1.md"
---

# systemd-analyze(1): Exit status

For most verbs, `0` is returned on success, and a non-zero failure code otherwise.

For the verb `compare-versions`, in the two-argument form, `12`, `0`, or `11` are returned if the second version string is respectively larger than, equal to, or smaller than the first. In the three-argument form, `0` or `1` are returned when the condition is respectively true or false.

For the verb `has-tpm2`, `0` is returned if a TPM2 device is discovered, supported, and used by firmware, driver, and userspace (i.e. `systemd`). Otherwise, the OR combination of the value `1` (in case firmware support is missing), `2` (in case driver support is missing), and `4` (in case userspace support is missing). If no TPM2 support is available at all, value `7` is hence returned.
