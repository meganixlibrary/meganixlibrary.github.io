---
title: "JSON User Records: Mapping to struct passwd and struct spwd"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#mapping-to-struct-passwd-and-struct-spwd"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: Mapping to struct passwd and struct spwd

When mapping classic UNIX user records (i.e. `struct passwd` and `struct spwd`) to JSON user records the following mappings should be applied:

| Structure | Field | Section | Field | Condition |
|----|----|----|----|----|
| `struct passwd` | `pw_name` | `regular` | `userName` |  |
| `struct passwd` | `pw_passwd` | `privileged` | `password` | (See notes below) |
| `struct passwd` | `pw_uid` | `regular` | `uid` |  |
| `struct passwd` | `pw_gid` | `regular` | `gid` |  |
| `struct passwd` | `pw_gecos` | `regular` | `realName` |  |
| `struct passwd` | `pw_dir` | `regular` | `homeDirectory` |  |
| `struct passwd` | `pw_shell` | `regular` | `shell` |  |
| `struct spwd` | `sp_namp` | `regular` | `userName` |  |
| `struct spwd` | `sp_pwdp` | `privileged` | `password` | (See notes below) |
| `struct spwd` | `sp_lstchg` | `regular` | `lastPasswordChangeUSec` | (if `sp_lstchg` > 0) |
| `struct spwd` | `sp_lstchg` | `regular` | `passwordChangeNow` | (if `sp_lstchg` == 0) |
| `struct spwd` | `sp_min` | `regular` | `passwordChangeMinUSec` |  |
| `struct spwd` | `sp_max` | `regular` | `passwordChangeMaxUSec` |  |
| `struct spwd` | `sp_warn` | `regular` | `passwordChangeWarnUSec` |  |
| `struct spwd` | `sp_inact` | `regular` | `passwordChangeInactiveUSec` |  |
| `struct spwd` | `sp_expire` | `regular` | `locked` | (if `sp_expire` in [0, 1]) |
| `struct spwd` | `sp_expire` | `regular` | `notAfterUSec` | (if `sp_expire` > 1) |

At this time almost all Linux machines employ shadow passwords, thus the `pw_passwd` field in `struct passwd` is set to `"x"`, and the actual password is stored in the shadow entry `struct spwd`'s field `sp_pwdp`.
