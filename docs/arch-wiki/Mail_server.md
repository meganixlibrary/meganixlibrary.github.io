---
title: "Mail server"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mail_server"
license: "GFDL-1.3-or-later"
aliases: ["Mail transfer agent"]
categories: ["Mail server"]
revision: 887490
updated: "2026-10-11"
---

# Mail server

**Related articles**

- [ClamAV](ClamAV.md)
- [SpamAssassin](SpamAssassin.md)

A mail server consists of multiple components. A [mail transfer agent](https://en.wikipedia.org/wiki/Message_transfer_agent) (MTA) receives and sends emails via [SMTP](https://en.wikipedia.org/wiki/Simple_Mail_Transfer_Protocol). Received and accepted emails are then passed to a [mail delivery agent](https://en.wikipedia.org/wiki/Mail_delivery_agent) (MDA), which stores the mail in a mailbox (usually in [mbox](https://en.wikipedia.org/wiki/mbox) or [Maildir](https://en.wikipedia.org/wiki/Maildir) format). If you want users to be able to remotely access their mail using [email clients](Category/Email_clients.md) (MUA), you need to run a [POP3](https://en.wikipedia.org/wiki/Post_Office_Protocol) and/or [IMAP](https://en.wikipedia.org/wiki/IMAP) server.

## Software

> **This article or section needs expansion.**
>
> **Reason:**
> - Add [mailutils](https://archlinux.org/packages/?name=mailutils) somewhere.
> - Addition of mailing list software
> - Find article or guide on how to create a "simple" mailing list with [Postfix](Postfix.md)
> - Differentiate between POP3 and IMAP servers (Dovecot etc.) and clients (fdm etc.)
>
> (Discuss in [Talk:Mail server#Should mailutils be added somewhere to mail server#software?](https://wiki.archlinux.org/title/Talk:Mail_server#Should_mailutils_be_added_somewhere_to_mail_server%23software?))

Below is a table containing all mail servers with the features they support.

> **Note:** In most cases not a single program in this table provides the complete suite of support you require; an MTA such as postfix needs to be paired with a MDA such as dovecot.

| Name | Mail transfer agent | Mail transfer agent | Mail delivery agent | Mail delivery agent | Sendmail | Mailing list | [JMAP](https://en.wikipedia.org/wiki/JMAP) | Notes |
|---|---|---|---|---|---|---|---|---|
| **Name** | **Sending** | **Receiving** | **POP3** | **IMAP** | **Sendmail** | **Mailing list** | **[JMAP](https://en.wikipedia.org/wiki/JMAP)** | **Notes** |
| **[dma](Dma.md)** | Yes | Yes | – | – | Yes | – | – | Does not support email domains; limited MTA receiving (see [Use Google SMTP](Dma.md#send-mails-through-googles-smtp-servers)) |
| **[Exim](Exim.md)** | Yes | Yes | – | – | Yes | – | – | – |
| **[OpenSMTPD](OpenSMTPD.md)** | Yes | Yes | – | – | Yes | – | – | – |
| **[Postfix](Postfix.md)** | Yes | Yes | – | – | Yes | Partially, through alias feature | – | – |
| **[Courier](Courier_Mail_Server.md)** | Yes | Yes | Yes | Yes | No | Yes | – | Includes a web client |
| **[Cyrus IMAP](https://en.wikipedia.org/wiki/Cyrus_IMAP_server)** | – | – | Yes | Yes | – | – | [Yes](https://www.cyrusimap.org/dev/imap/developer/jmap.html) | Can be installed from [cyrus-imapd](https://aur.archlinux.org/packages/cyrus-imapd/) (AUR) |
| **[Dovecot](Dovecot.md)** | – | – | Yes | Yes | – | – | No, [requested](https://dovecot.org/pipermail/dovecot/2016-November/106262.html) | – |
| **[UW IMAP](UW_IMAP.md)** | Yes using [c-client](https://aur.archlinux.org/packages/c-client/) (AUR) | – | Yes | Yes | Yes [c-client](https://aur.archlinux.org/packages/c-client/) (AUR) has same capabilities | – | – | Project is abandoned |
| **[msmtp](Msmtp.md)** | Yes | No | – | – | Yes msmtp has same capabilities | – | – | – |
| **[Sendmail](Sendmail.md)** | Yes | No | – | – | Yes | – | – | Sendmail implementation is deprecated |
| **[sSMTP](SSMTP.md)** | Yes | No | – | – | Yes | – | – | – |
| **[fdm](Fdm.md)** | – | – | Yes | Yes | – | – | – | Can also fetch mail from standard input (stdin) |
| **[Procmail](Procmail.md)** | – | – | Partially, see module [\[1\]](https://pm-doc.sourceforge.net/doc/#procmail_module_library_project) | No | – | – | – | Only reads mail through standard input (stdin), upstream is unmaintained |
| **[Maildrop](Courier_Mail_Server.md)** | – | – | No | No | – | – | – | Only supports receiving emails over standard input (stdin) |
| **[Stalwart](https://stalw.art/)** | Yes | Yes | Yes | Yes | – | – | Yes | – |

> **Note:**
> - Sendmail executables are command line tools which allow the sending of emails over SMTP.
> - "Sending" and "Receiving" columns refer to the ability to send emails over SMTP and receive emails over SMTP.
> - "Mailing list" software, allow for the creation of mailing lists, see [Mailing lists](https://en.wikipedia.org/wiki/Mailing_list).

## Ports

| Purpose | Port | Protocol | Encryption |
|---|---|---|---|
| Accept mail from other MTAs. | 25 | [SMTP](https://en.wikipedia.org/wiki/Simple_Mail_Transfer_Protocol) | STARTTLS |
| Accept submissions from MUAs. | 587 | [SMTP](https://en.wikipedia.org/wiki/Simple_Mail_Transfer_Protocol) | STARTTLS |
| Accept submissions from MUAs. | 465 | [SMTPS](https://en.wikipedia.org/wiki/SMTPS) | implicit TLS |
| Let MUAs access mail. | 110 | [POP3](https://en.wikipedia.org/wiki/Post_Office_Protocol#STARTTLS) | STARTTLS |
| Let MUAs access mail. | 995 | [POP3S](https://en.wikipedia.org/wiki/Post_Office_Protocol#STARTTLS) | Implicit TLS |
| Let MUAs access mail. | 143 | [IMAP](https://en.wikipedia.org/wiki/Internet_Message_Access_Protocol#Security) | STARTTLS |
| Let MUAs access mail. | 993 | [IMAPS](https://en.wikipedia.org/wiki/Internet_Message_Access_Protocol#Security) | implicit TLS |

> **Note:**
> - Implicit TLS is more secure than [STARTTLS](https://en.wikipedia.org/wiki/Opportunistic_TLS) because the latter is vulnerable to [man-in-the-middle attacks](https://en.wikipedia.org/wiki/Man-in-the-middle_attack). For more information, see [\[2\]](https://serverfault.com/questions/523804/is-starttls-less-safe-than-tls-ssl) and [RFC:8314](https://tools.ietf.org/html/rfc8314).
> - The table above contains the generic ports to be used, however mail servers could use other ports, ensure to check with your mail provider to ensure the ports are correct. The only port which remains constant is port 25, the relay port is expected to be open otherwise emails will not be relayed through a specific server (However some software does support setting custom relay ports).

## MX record

Hosting a mail server requires a [domain name](https://en.wikipedia.org/wiki/Domain_name) with an [MX record](https://en.wikipedia.org/wiki/MX_record) pointing to the domain name of your mail transfer agent. The domain name used as the value of the MX record must map to at least one [address record](https://en.wikipedia.org/wiki/A_record) (A, AAAA) and must not have a [CNAME record](https://en.wikipedia.org/wiki/CNAME_record) to conform with [RFC 2181](https://tools.ietf.org/html/rfc2181#section-10.3), otherwise you may not get mail from some mail servers. Configuring DNS records is usually done from the configuration interface of your [domain name registrar](https://en.wikipedia.org/wiki/Domain_name_registrar).

## Authentication

> **This article or section is a candidate for merging with [Mail server#Software](Mail_server.md#software).** **Notes:** This section can be merged with the list of mail server software above. (Discuss in [Talk:Mail server](https://wiki.archlinux.org/title/Talk:Mail_server))

There are various [email authentication](https://en.wikipedia.org/wiki/Email_authentication) techniques, please refer to [TLS-RPT, DANE and MTA-STS](TLS-RPT,_DANE_and_MTA-STS.md) in addition to the following sections.

### Sender Policy Framework

From [Wikipedia](https://en.wikipedia.org/wiki/Sender_Policy_Framework):

**Sender Policy Framework** (**SPF**) is an email validation protocol designed to detect and block email spoofing by providing a mechanism to allow receiving mail exchangers to verify that incoming mail from a domain comes from an IP Address authorized by that domain's administrators.

To allow other mail exchangers to validate mails apparently sent from your domain, you need to set a DNS TXT record as explained in the [Wikipedia article](https://en.wikipedia.org/wiki/Sender_Policy_Framework) (there is also [an online wizard](https://www.spfwizard.net/)). To validate incoming mail using SPF you need to configure your mail transfer agent to use a SPF implementation. There are several SPF implementations available: [libspf2](https://archlinux.org/packages/?name=libspf2), [perl-mail-spf](https://archlinux.org/packages/?name=perl-mail-spf) and [perl-mail-spf-query](https://archlinux.org/packages/?name=perl-mail-spf-query).

**SPF validation support**

|  |  |
|---|---|
| **[Courier](Courier_Mail_Server.md)** | Yes, built-in |
| **[Postfix](Postfix.md)** | [Yes](Postfix.md#sender-policy-framework) |
| **[Sendmail](Sendmail.md)** | through [Milter](https://en.wikipedia.org/wiki/Milter) and [spfmilter-acme](https://aur.archlinux.org/packages/spfmilter-acme/) (AUR) |
| **[Exim](Exim.md)** | [Yes](https://github.com/Exim/exim/wiki/SPF), requires [libspf2](https://archlinux.org/packages/?name=libspf2) |
| **[OpenSMTPD](OpenSMTPD.md)** | No |

The following websites let you validate your SPF record:

- [SPF Record Checker](https://www.kitterman.com/spf/validate.html)
- [SPF Email test](https://www.appmaildev.com/en/spf)

> **Tip:** SPF can even be helpful for domains not used to send email. Publishing a policy like `v=spf1 -all` makes any mail server enforcing SPF reject emails from your domain name, thus preventing misuse.

### Sender Rewriting Scheme

The [Sender Rewriting Scheme](https://en.wikipedia.org/wiki/Sender_Rewriting_Scheme) (SRS) is a secure scheme to allow forwardable bounces for server-side forwarded emails without breaking the [Sender Policy Framework](Mail_server.md#sender-policy-framework).

For [Postfix](Postfix.md), see [Postfix#Sender Rewriting Scheme](Postfix.md#sender-rewriting-scheme).

### DKIM

[DomainKeys Identified Mail](https://en.wikipedia.org/wiki/DomainKeys_Identified_Mail) (DKIM) is a domain-level email authentication method designed to detect email spoofing.

Available DKIM implementations are [OpenDKIM](OpenDKIM.md) and [perl-mail-dkim](https://archlinux.org/packages/?name=perl-mail-dkim).

### ARC

ARC is an experimental Standard, the [Authenticated Received Chain (ARC)](https://en.wikipedia.org/wiki/Authenticated_Received_Chain) email authentication system. It allows an intermediate mail server like a mailing list or forwarding service to sign an email's original authentication results. ARC is implemented by Google, Microsoft, ProtonMail, Fastmail, and others.

Available ARC implementations are [rspamd](https://archlinux.org/packages/?name=rspamd) (as a module of rspamd), and [OpenARC](OpenARC.md) (standalone).

## Testing

There are several options to help you test DNS records, deliver ability, and encryption support.

### Dedicated tools

- [swaks](https://archlinux.org/packages/?name=swaks)

### Dedicated websites

There are several handy web sites that can help you testing.

- <https://mxtoolbox.com/>
- <https://www.suped.com/tools/email-tester>
- <https://www.mail-tester.com/> (3 free tries only!)
- <https://www.checktls.com/>
- <https://pingability.com/zoneinfo.jsp>
- <https://www.mailhardener.com/tools/>
- <https://checkcybersecurity.service.ncsc.gov.uk/email-security-check>
- <https://ssl-tools.net/mailservers>

## Tips and tricks

### Removing IP addresses from emails

Most mail servers can be configured to strip users' IP addresses and [user agents](https://en.wikipedia.org/wiki/User_agent) from outgoing mail.

### Scanning emails for viruses

See [ClamAV](ClamAV.md) for email antivirus scanning.

### Spam filtering

See [SpamAssassin](SpamAssassin.md) for filtering of spam emails.

### Webmail

See [List of applications/Internet#Web-based](List_of_applications/Internet/communication.md#web-based).

## See also

- [Comparison of mail servers](https://en.wikipedia.org/wiki/Comparison_of_e-mail_servers) - Further comparison of mail servers, including ones which are not supported by Arch Linux
- [Sieve](https://en.wikipedia.org/wiki/Sieve_%28mail_filtering_language%29) – a mail filtering programming language
- [Webmail](https://en.wikipedia.org/wiki/Webmail)
