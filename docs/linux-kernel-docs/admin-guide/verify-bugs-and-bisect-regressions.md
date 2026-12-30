---
title: "How to verify bugs and bisect regressions"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/verify-bugs-and-bisect-regressions.html"
license: "GPL-2.0-or-later OR CC-BY-4.0"
---

# How to verify bugs and bisect regressions

This document describes how to check if some Linux kernel problem occurs in code currently supported by developers -- to then explain how to locate the change causing the issue, if it is a regression (e.g. did not happen with earlier versions).

The text aims at people running kernels from mainstream Linux distributions on commodity hardware who want to report a kernel bug to the upstream Linux developers. Despite this intent, the instructions work just as well for users who are already familiar with building their own kernels: they help avoid mistakes occasionally made even by experienced developers.

## Parts of this page

- [The essence of the process (aka 'TL;DR')](verify-bugs-and-bisect-regressions/the-essence-of-the-process-aka-tldr.md)
- [Step-by-step guide on how to verify bugs and bisect regressions](verify-bugs-and-bisect-regressions/step-by-step-guide-on-how-to-verify-bugs-and-bisect-regressions.md)
- [Reference section for the step-by-step guide](verify-bugs-and-bisect-regressions/reference-section-for-the-step-by-step-guide.md)
- [Additional information](verify-bugs-and-bisect-regressions/additional-information.md)
