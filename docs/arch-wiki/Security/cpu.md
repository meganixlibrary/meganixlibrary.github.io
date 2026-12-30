---
title: "Security: CPU"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#CPU"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: CPU

## Microcode

See [microcode](../Microcode.md) for information on how to install important security updates for your CPU's microcode.

## Hardware vulnerabilities

Some CPUs contain hardware vulnerabilities. See the [kernel documentation on hardware vulnerabilities](https://docs.kernel.org/admin-guide/hw-vuln/) for a list of these vulnerabilities, as well as mitigation selection guides to help customize the kernel to mitigate these vulnerabilities for specific usage scenarios.

To check if you are affected by a known vulnerability, run the following:

```
$ grep -r . /sys/devices/system/cpu/vulnerabilities/
```

In most cases, updating the kernel and microcode will mitigate vulnerabilities.

### Simultaneous multithreading (hyper-threading)

[Simultaneous multithreading](https://en.wikipedia.org/wiki/Simultaneous_multithreading) (SMT), also called hyper-threading on Intel CPUs, is a hardware feature that may be a source of [L1 Terminal Fault](https://docs.kernel.org/admin-guide/hw-vuln/l1tf.html) and [Microarchitectural Data Sampling](https://docs.kernel.org/admin-guide/hw-vuln/mds.html) vulnerabilities. The Linux kernel and microcode updates contain mitigations for known vulnerabilities, but [disabling SMT may still be required on certain CPUs if untrusted virtualization guests are present](https://docs.kernel.org/admin-guide/hw-vuln/l1tf.html#virtualization-with-untrusted-guests).

> **Note:** Disabling SMT is something mostly hypervisors benefit from.[\[2\]](https://security.stackexchange.com/questions/219753/sacrificing-30-of-my-cpu-performance-by-disabling-hyper-threading-to-fully-mi/219759#219759) On an ordinary system it has very little to no security benefits.

SMT can often be disabled in your system's firmware. Consult your motherboard or system documentation for more information. You can also disable SMT in the kernel by adding the following [kernel parameter](../Kernel_parameters.md):

```
mitigations=auto,nosmt
```
