---
title: "Neural processing unit"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Neural_processing_unit"
license: "GFDL-1.3-or-later"
categories: ["Development"]
revision: 871491
updated: "2026-04-18"
---

# Neural processing unit

**Related articles**

- [General-purpose computing on graphics processing units](General-purpose_computing_on_graphics_processing_units.md)

[Neural processing units](https://en.wikipedia.org/wiki/Neural_processing_unit) (NPU) are specialized processors designed to accelerate machine learning and AI-related tasks. They are commonly integrated into modern SoCs (System-on-Chip), including those found in mobile devices, single-board computers, and some newer laptops and desktops. NPUs help offload computation from the CPU and GPU, improving performance and reducing power consumption for AI workloads.

## Installation

### AMD XDNA

The AMD XDNA-based NPU is supported via the `amdxdna` kernel driver, which is included in recent versions of the Linux kernel and enabled automatically.

To verify if the NPU has been detected and initialized:

```
$ journalctl -kg xdna
```

You can also check with *rocminfo*:

```
$ /opt/rocm/bin/rocminfo
```

Look for agents indicating XDNA or NPU support in the output. If properly working, an agent should list ISAs under the `ISA Info` entry.

### Intel NPU

The Intel NPU driver is included in the latest version of the [linux](https://archlinux.org/packages/?name=linux) package.

To verify whether the system detects the NPU:

```
$ journalctl -kg intel_vpu
```

or

```
$ lspci -knnd ::1200
```

## List of NPU-accelerated software

- [tensorflow](https://archlinux.org/packages/?name=tensorflow) Library for computation using data flow graphs for scalable machine learning
- [fastflowlm](https://archlinux.org/packages/?name=fastflowlm) FastFlowLM (FLM) delivers an Ollama-style developer experience optimized for tile-structured NPU accelerators.

> **This article or section needs expansion.** **Reason:** More applications may support NPUs; contributions welcome. (Discuss in [Talk:Neural processing unit](https://wiki.archlinux.org/title/Talk:Neural_processing_unit))

## See also

- [AMD XDNA homepage](https://www.amd.com/en/technologies/xdna.html)
- [Linux kernel documentation: AMD XDNA](https://docs.kernel.org/accel/amdxdna/index.html)
