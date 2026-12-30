---
title: "The kernel's command-line parameters: spectre_v2_user="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=spectre_v2_user%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: spectre_v2_user=

```
spectre_v2_user=
                [X86] Control mitigation of Spectre variant 2
                (indirect branch speculation) vulnerability between
                user space tasks

                on      - Unconditionally enable mitigations. Is
                          enforced by spectre_v2=on

                off     - Unconditionally disable mitigations. Is
                          enforced by spectre_v2=off

                prctl   - Indirect branch speculation is enabled,
                          but mitigation can be enabled via prctl
                          per thread.  The mitigation control state
                          is inherited on fork.

                prctl,ibpb
                        - Like "prctl" above, but only STIBP is
                          controlled per thread. IBPB is issued
                          always when switching between different user
                          space processes.

                seccomp
                        - Same as "prctl" above, but all seccomp
                          threads will enable the mitigation unless
                          they explicitly opt out.

                seccomp,ibpb
                        - Like "seccomp" above, but only STIBP is
                          controlled per thread. IBPB is issued
                          always when switching between different
                          user space processes.

                auto    - Kernel selects the mitigation depending on
                          the available CPU features and vulnerability.

                Default mitigation: "prctl"

                Not specifying this option is equivalent to
                spectre_v2_user=auto.
```
