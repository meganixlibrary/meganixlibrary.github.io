---
title: "systemd.exec(5): Sandboxing: BPFDelegateAttachments="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#BPFDelegateAttachments="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: BPFDelegateAttachments=

Accepts a list of BPF attach points to allow or `any` to allow everything. Defaults to none. The accepted values are: [a list that upstream's build generates, not in this copy] This will set the `delegate_attachs` bpffs mount option.

Requires `PrivateBPF=yes` to be effective, see `PrivateBPF=` more details.

Added in version 258.
