---
title: "Identity management"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Identity_management"
license: "GFDL-1.3-or-later"
categories: ["Networking", "Authentication"]
revision: 835139
updated: "2025-06-04"
---

# Identity management

**Related articles**

- [LDAP authentication](LDAP_authentication.md)
- [Security](Security.md)

[Identity management](https://en.wikipedia.org/wiki/Identity_management) (IDM), sometimes also identity and access management (IAM), deals with how users gain a digital identity, the roles, and sometimes the permission granted to this identity.

## Software

There is a number of software which helps doing identity management. Amongst, in alphabetical order, tools and related:

- [Google Authenticator](Google_Authenticator.md), two-step authentication, using one time passwords.
- [Initiative for Open Authentication](Initiative_for_Open_Authentication.md), standardization on how to get an access token for a web API call. Includes passwords, but will in future use WebAuthn.
- kanidm, some [info here](https://fy.blackhats.net.au/blog/html/2019/09/18/announcing_kanidm_a_new_idm_project.html). Successor of LDAP, Kerberos. Server side of WebAuthn.
- [Kerberos](Kerberos.md), with [Active Directory integration](Active_Directory_integration.md), [FreeIPA](FreeIPA.md)
- [LDAP authentication](LDAP_authentication.md), passwords in a central server.
- [PAM](PAM.md), Linux pluggable authentication modules. Kerberos, LDAP, kanidm, etc. can be plugged into Linux.
- [Universal 2nd Factor](Universal_2nd_Factor.md), replaced by WebAuthn.
- [Users and groups](Users_and_groups.md). can be stored on a system or centrally via LDAP, kanidm.
- [WebAuthn](WebAuthn.md), browser web authentication API, replacement for password authentication, backwards compatible with Universal 2nd Factor.
