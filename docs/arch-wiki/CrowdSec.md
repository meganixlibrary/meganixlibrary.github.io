---
title: "CrowdSec"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CrowdSec"
license: "GFDL-1.3-or-later"
categories: ["Firewalls"]
revision: 885400
updated: "2026-09-08"
---

# CrowdSec

**Related articles**

- [Fail2ban](Fail2ban.md)
- [Security](Security.md)

CrowdSec is an open-source and lightweight software that allows you to detect peers with malevolent behaviors and block them from accessing your systems at various levels (infrastructural, system, applicative). CrowdSec bouncers are standalone software pieces in charge of acting upon a decision taken by crowdsec : block an IP, present a captcha, enforce MFA on a given user, etc.

## Installation

Install the [crowdsec](https://aur.archlinux.org/packages/crowdsec/) (AUR) packages, and CrowdSec firewall bouncer [cs-firewall-bouncer](https://aur.archlinux.org/packages/cs-firewall-bouncer/) (AUR).

[Enable/start](Help/Reading.md#control-of-systemd-units) `crowdsec.service`

## Usage

Enroll your CrowdSec instance to Crowdsec console:

```
# cscli  console enroll your_enroll_key
```

You can get your key from [upstream](https://app.crowdsec.net/instances).

### Hub management

Lists installed parsers, scenarios and collections:

```
# cscli hub list
```

[Parsers](https://docs.crowdsec.net/docs/log_processor/parsers/intro/) parse string from logs or previous parsers. To install `crowdsecurity/sshd-logs` parser:

```
# cscli parsers install crowdsecurity/sshd-logs
```

[Scenarios](https://docs.crowdsec.net/docs/log_processor/scenarios/intro) receive events and can detect attacks and produce alerts. Install `crowdsecurity/ssh-slow-bf` scenario:

```
# cscli scenarios install crowdsecurity/ssh-slow-bf
```

[Collections](https://docs.crowdsec.net/docs/log_processor/collections/intro) are bundle of parsers, scenarios, postoverflows. Install `crowdsecurity/whitelist-good-actors` collection:

```
# cscli collections install crowdsecurity/whitelist-good-actors
```

Update installed parsers, scenarios and collections:

```
# cscli hub update
# cscli hub upgrade
```

### Decisions management

List active decisions:

```
# cscli decisions list
```

Manually add a decision (ban):

```
# cscli decisions add --ip 1.2.3.4 --duration 24h --reason "web bruteforce"
```

Remove a decision:

```
# cscli decisions delete --ip 1.2.3.4
```

List past alerts:

```
# cscli alerts list --since 1h
```

Alerts will include expired or deleted decisions.

## See also

- [CrowdSec introduction](https://docs.crowdsec.net/docs/intro/)
- [CrowdSec concepts overview](https://docs.crowdsec.net/docs/concepts)
- [Crowdsec bouncers introduction](https://docs.crowdsec.net/u/bouncers/intro/)
