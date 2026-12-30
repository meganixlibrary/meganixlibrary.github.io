---
title: "systemd.unit(5)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.unit.html"
license: "LGPL-2.1-or-later"
summary: "Unit configuration"
---

# systemd.unit(5)

systemd.unit — Unit configuration

`service.service`, `socket.socket`, `device.device`, `mount.mount`, `automount.automount`, `swap.swap`, `target.target`, `path.path`, `timer.timer`, `slice.slice`, `scope.scope`

### System Unit Search Path

- `/etc/systemd/system.control/*`
- `/run/systemd/system.control/*`
- `/run/systemd/transient/*`
- `/run/systemd/generator.early/*`
- `/etc/systemd/system/*`
- `/etc/systemd/system.attached/*`
- `/run/systemd/system/*`
- `/run/systemd/system.attached/*`
- `/run/systemd/generator/*`
- `…`
- `/usr/local/lib/systemd/system/*`
- `/usr/lib/systemd/system/*`
- `/run/systemd/generator.late/*`

### User Unit Search Path

- `~/.config/systemd/user.control/*`
- `$XDG_RUNTIME_DIR/systemd/user.control/*`
- `$XDG_RUNTIME_DIR/systemd/transient/*`
- `$XDG_RUNTIME_DIR/systemd/generator.early/*`
- `~/.config/systemd/user/*`
- `$XDG_CONFIG_DIRS/systemd/user/*`
- `/etc/systemd/user/*`
- `$XDG_RUNTIME_DIR/systemd/user/*`
- `/run/systemd/user/*`
- `$XDG_RUNTIME_DIR/systemd/generator/*`
- `$XDG_DATA_HOME/systemd/user/*`
- `$XDG_DATA_DIRS/systemd/user/*`
- `…`
- `/usr/local/lib/systemd/user/*`
- `/usr/lib/systemd/user/*`
- `$XDG_RUNTIME_DIR/systemd/generator.late/*`

## Parts of this page

- [Description](systemd.unit.5/description.md)
- [String Escaping for Inclusion in Unit Names](systemd.unit.5/string-escaping-for-inclusion-in-unit-names.md)
- [Automatic dependencies](systemd.unit.5/automatic-dependencies.md)
- [Unit File Load Path](systemd.unit.5/unit-file-load-path.md)
- [Unit Garbage Collection](systemd.unit.5/unit-garbage-collection.md)
- [[Unit] Section Options](systemd.unit.5/unit-section-options.md)
- [Mapping of unit properties to their inverses](systemd.unit.5/mapping-of-unit-properties-to-their-inverses.md)
- [[Install] Section Options](systemd.unit.5/install-section-options.md)
- [Specifiers](systemd.unit.5/specifiers.md)
- [Examples](systemd.unit.5/examples.md)
- [See Also](systemd.unit.5/see-also.md)
