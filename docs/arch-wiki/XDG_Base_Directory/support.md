---
title: "XDG Base Directory: Support"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XDG_Base_Directory#Support"
license: "GFDL-1.3-or-later"
aliases: ["XDG Base Directory support"]
categories: ["Freedesktop.org", "Configuration files", "Development"]
revision: 888864
updated: "2026-10-27"
part_of: "XDG_Base_Directory.md"
---

# XDG Base Directory: Support

> **This article or section is out of date.** **Reason:** some of these have gotten support now meaning that the ones in hardcoded/partial needs to be checked (Discuss in [Talk:XDG Base Directory](https://wiki.archlinux.org/title/Talk:XDG_Base_Directory))

> **This article or section needs expansion.** **Reason:** The current supported/partial/hardcoded split is not detailed enough and can be misleading. The tables could be merged into one (with more fields added on how the programs work with the specification) or differently named categories could be used. (Discuss in [Talk:XDG Base Directory#Add description of support categories](https://wiki.archlinux.org/title/Talk:XDG_Base_Directory#Add_description_of_support_categories))

This section exists to catalog the growing set of software using the [XDG Base Directory Specification](https://specifications.freedesktop.org/basedir-spec/latest/) introduced in 2003. This is here to demonstrate the viability of this specification by listing commonly found dotfiles and their support status. For those not currently supporting the Base Directory Specification, workarounds will be demonstrated to emulate it instead.

The workarounds will be limited to anything not involving patching the source, executing code stored in [environment variables](../Environment_variables.md) or compile-time options. The rationale for this is that configurations should be portable across systems and having compile-time options prevent that.

Hopefully this will provide a source of information about exactly what certain kinds of dotfiles are and where they come from.

## Parts of this page

- [Contributing](support/contributing.md)
- [Supported](support/supported.md)
- [Partial](support/partial.md)
- [Hardcoded](support/hardcoded.md)
