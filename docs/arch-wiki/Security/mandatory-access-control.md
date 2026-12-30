---
title: "Security: Mandatory access control"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Mandatory_access_control"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Mandatory access control

[Mandatory access control](https://en.wikipedia.org/wiki/Mandatory_Access_Control) (MAC) is a type of security policy that differs significantly from the [discretionary access control](https://en.wikipedia.org/wiki/Discretionary_Access_Control) (DAC) used by default in Arch and most Linux distributions. MAC essentially means that every action a program could perform that affects the system in any way is checked against a security ruleset. This ruleset, in contrast to DAC methods, cannot be modified by users. Using virtually any mandatory access control system will significantly improve the security of your computer, although there are differences in how it can be implemented.

## Pathname MAC

Pathname-based access control is a simple form of access control that offers permissions based on the path of a given file. The downside to this style of access control is that permissions are not carried with files if they are moved around the system. On the positive side, pathname-based MAC can be implemented on a much wider range of file systems, unlike labels-based alternatives.

- [AppArmor](../AppArmor.md) is a [Canonical](https://en.wikipedia.org/wiki/Canonical_%28company%29)-maintained MAC implementation seen as an "easier" alternative to SELinux.
- [TOMOYO](../TOMOYO_Linux.md) is another simple, easy-to-use system offering mandatory access control. It is designed to be both simple in usage and in implementation, requiring very few dependencies.

## Labels MAC

Labels-based access control means the extended attributes of a file are used to govern its security permissions. While this system is arguably more flexible in its security offerings than pathname-based MAC, it only works on file systems that support these extended attributes.

- [SELinux](../SELinux.md), based on an [NSA](https://en.wikipedia.org/wiki/NSA) project to improve Linux security, implements MAC completely separate from system users and roles. It offers an extremely robust multi-level MAC policy implementation that can easily maintain control of a system that grows and changes past its original configuration.

## Access Control Lists

[Access Control Lists](../Access_Control_Lists.md) (ACLs) are an alternative to attaching rules directly to the file system in some way. ACLs implement access control by checking program actions against a list of permitted behavior.
