---
title: "OpenDKIM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenDKIM"
license: "GFDL-1.3-or-later"
aliases: ["DKIM"]
categories: ["Mail server"]
revision: 861790
updated: "2026-01-17"
---

# OpenDKIM

[OpenDKIM](http://www.opendkim.org/) is an open source implementation of the [DomainKeys Identified Mail](https://en.wikipedia.org/wiki/DomainKeys_Identified_Mail) (DKIM) sender authentication system.

DKIM is supported by most common mail providers, including Yahoo, Google and Outlook.com.

Basically, DKIM digitally signs all messages from the server to verify that the message actually was sent from the domain in question and is not forged or modified.

- The sender's mail server signs outgoing email with the private key.
- When the message arrives, the receiver (or their server) reads the public key from the domain’s TXT records and verifies the signature.

This ensures the message was sent from a server whose private key matches the domain's public key.

See [RFC 6376](https://tools.ietf.org/html/rfc6376) for more information.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [opendkim](https://archlinux.org/packages/?name=opendkim) package.

## Configuration

The main configuration file for the signing service is `/etc/opendkim/opendkim.conf`.

- Copy/move the sample configuration file `/usr/share/doc/opendkim/opendkim.conf.sample` to `/etc/opendkim/opendkim.conf` and change the following options:

`/etc/opendkim/opendkim.conf`
```
Domain                  example.com
KeyFile                 /path/to/keys/server1.private
Selector                myselector
Socket                  inet:8891@localhost
UserID                  opendkim
```

- Socket address is the one specified in `/etc/postfix/main.cf`. This is what `/etc/postfix/main.cf` should contain:

`/etc/postfix/main.cf`
```
# For use by dkim milter
smtpd_milters = inet:localhost:8891
non_smtpd_milters = $smtpd_milters
milter_default_action = accept
```

- To generate a secret signing key, specify the domain used to send mails and a selector which is used to refer to the key. The selector may be any value. See the RFC for details, but alpha-numeric strings should be OK:

```
$ opendkim-genkey -r -s myselector -d example.com
```

- Sometimes mails get reformatted on their way (e.g. tab exchanged for spaces), rendering the DKIM signature invalid. To prevent trivial reformatting in header and body destroying trust, there is *Canonicalization*, a policy stating how strict formatting is to be conserved. Available settings are *simple* for no reformatting allowed and *relaxed* for some reformatting allowed. For details see [RFC 4871 3.4](https://tools.ietf.org/html/rfc4871#section-3.4). These can be set individually for header and body:

`/etc/opendkim/opendkim.conf`
```
...
Canonicalization        relaxed/simple
...
```

This example allows some reformatting of the header but not in the message body. Default settings for openDKIM are *simple/simple*.

- Other configuration options are available. Make sure to read the documentation.
- [Enable/start](Help/Reading.md#control-of-systemd-units) the `opendkim.service`.

## DNS Record

Add a **DNS TXT** record with the selector and public key. The correct record is generated with the private key and can be found in `myselector.txt` in the same location as the private key.

Example:

```
myselector._domainkey   IN	 TXT	"v=DKIM1; p=...................."
```

There are several other switches available for the record (see [RFC 4871 3.6.1](https://tools.ietf.org/html/rfc4871#section-3.6.1)), the most interesting might be the `t=y` which enables testing mode, signaling a checking receiver that the mail must not be treated differently from an unsigned mail, regardless of the state of the signature.

Check that the DNS record has been correctly updated:

```
$ host -t TXT myselector._domainkey.example.com
```

You may also check that the DKIM DNS record is properly formated using one of the [DKIM Key checkers](https://dkimcore.org/tools/) available on the web.

## Postfix integration

Either add the following lines to `main.cf`:

`/etc/postfix/main.cf`
```
non_smtpd_milters=inet:127.0.0.1:8891
smtpd_milters=inet:127.0.0.1:8891
```

To integrate DKIM and DMARC use unix sockets instead, set the UMask to give the group write access to the socket, and add the postfix user to the opendkim group:

`/etc/opendkim/opendkim.conf`
```
Socket                  local:/run/opendkim/opendkim.sock
UMask                   002
```

`/etc/postfix/main.cf`
```
non_smtpd_milters = unix:/run/opendkim/opendkim.sock,
                    unix:/run/opendmarc/opendmarc.sock
smtpd_milters = unix:/run/opendkim/opendkim.sock,
                unix:/run/opendmarc/opendmarc.sock
```

Or change smtpd options in `master.cf`:

`/etc/postfix/master.cf`
```
smtp      inet  n       -       n       -       -       smtpd
  -o smtpd_client_connection_count_limit=10
  -o smtpd_milters=inet:127.0.0.1:8891

submission inet n       -       n       -       -       smtpd
  -o smtpd_enforce_tls=no
  -o smtpd_sasl_auth_enable=yes
  -o smtpd_client_restrictions=permit_sasl_authenticated,reject
  -o smtpd_sasl_path=smtpd
  -o cyrus_sasl_config_path=/etc/sasl2
  -o smtpd_milters=inet:127.0.0.1:8891
```

## Sendmail integration

Edit the `sendmail.mc` file and add the following line, **after the last line** starting with `FEATURE`:

`/etc/mail/sendmail.mc`
```
INPUT_MAIL_FILTER(`opendkim', `S=inet:8891@localhost')
```

Rebuild the `sendmail.cf` file with:

```
# m4 /etc/mail/sendmail.mc > /etc/mail/sendmail.cf
```

And then [restart](Help/Reading.md#control-of-systemd-units) the `sendmail.service`.

## Multiple domains

To provide mail server service to multiple virtual domains on the same server, modify the basic configuration as below:

Provide these directives:

`/etc/opendkim/opendkim.conf`
```
KeyTable                refile:/etc/opendkim/KeyTable
SigningTable            refile:/etc/opendkim/SigningTable
ExternalIgnoreList      refile:/etc/opendkim/TrustedHosts
InternalHosts           refile:/etc/opendkim/TrustedHosts
```

> **Note:** Multiple domains may use a single DKIM key.

Create the following two files to tell opendkim where to find the correct keys. You can use the same key for all the domains or generate a key for each domain. Make changes to match your settings. Add more lines as needed. In the following example, `example1.com` and `example3.com` share the same key.

`/etc/opendkim/KeyTable`
```
myselector._domainkey.example1.com example1.com:myselector:/etc/opendkim/keys/domain1.com/myselector.private
myselector._domainkey.example2.com example2.com:myselector:/etc/opendkim/keys/domain2.com/myselector.private
myselector._domainkey.example3.com example3.com:myselector:/etc/opendkim/keys/domain1.com/myselector.private
...
```

`/etc/opendkim/SigningTable`
```
*@example1.com myselector._domainkey.example1.com
*@example2.com myselector._domainkey.example2.com
*@example3.com myselector._domainkey.example3.com
...
```

An extant `/etc/opendkim/TrustedHosts` file tells opendkim who may use the keys. This is referenced by the `ExternalIgnoreList` directive in the configuration file. Opendkim ignores this list of hosts when verifying incoming mail.

Because it is also referenced by the `InternalHosts` directive, this same list of hosts is be considered "internal," and opendkim signs their outgoing mail. Remember to change `<server_ip>` to the correct server IP address:

`/etc/opendkim/TrustedHosts`
```
127.0.0.1
::1
localhost
<server_ip>
hostname.example1.com
example1.com
hostname.example2.com
example2.com
...
```

Change ownership of all files to opendkim:

```
# chown -R opendkim:mail /etc/opendkim
```

Add a DNS TXT record with your selector and public key for each of the domains.

You can now [restart](Help/Reading.md#control-of-systemd-units) opendkim.

## Security

The default configuration for the OpenDKIM daemon is less than ideal from a security point of view (all those are minor security issues):

- The OpenDKIM daemon does not need to run as `root` at all (the configuration suggested earlier will have OpenDKIM drop `root` privileges by itself, but systemd can do this too and much earlier).
- If your mail daemon is on the same host as the OpenDKIM daemon, there is no need for localhost tcp sockets and unix sockets may be used instead, allowing classic user/group access controls.
- OpenDKIM is using the `/tmp` folder by default whereas it could use its own folder with additional access restrictions.

> **Note:** This example is for a single domain setup.

The following configuration files will fix most of those issues (assuming you are using Postfix) and drop some unnecessary options in the systemd service unit:

`/etc/opendkim/opendkim.conf`
```
BaseDirectory           /var/lib/opendkim
Domain                  example.com
KeyFile                 /etc/opendkim/myselector.private
Selector                myselector
Socket                  local:/run/opendkim/opendkim.sock
Syslog                  Yes
TemporaryDirectory      /run/opendkim
UMask                   002
```

`/etc/systemd/system/opendkim.service`
```
[Unit]
Description=OpenDKIM daemon
After=network.target remote-fs.target nss-lookup.target

[Service]
Type=forking
User=opendkim
Group=postfix
ExecStart=/usr/bin/opendkim -x /etc/opendkim/opendkim.conf
RuntimeDirectory=opendkim
RuntimeDirectoryMode=0750

[Install]
WantedBy=multi-user.target
```

Edit `/etc/postfix/main.cf` accordingly to make Postfix listen to this unix socket:

`/etc/postfix/main.cf`
```
smtpd_milters = unix:/run/opendkim/opendkim.sock
non_smtpd_milters = unix:/run/opendkim/opendkim.sock
```

## Troubleshooting

### Error: "milter-reject: END-OF-MESSAGE from localhost"

Most likely the Postfix milter protocol is set wrong in `/etc/postfix/main.cf`:

```
# Postfix ≥ 2.6
milter_protocol = 6
# 2.3 ≤ Postfix ≤ 2.5
milter_protocol = 2
```

### Authentication-Results: "dkim=neutral (bad format) header.i=@example.com"

Most likely this was caused by the DNS TXT records for given selector split into three or more resource record (RR). The authenticator, when concating the records got wrong record value.

For example, given DNS TXT record for selector "default.\_domainkey.example.com" with the correct, expected value

```
"v=DKIM1; k=rsa; s=email; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAqrXzI8BMAv3rTYU9FA4F1m2aLyT7JF8qnhTuqWibR/X55ZxoUX8fceXkRbM03tgn+1UWo5mbNN5siLPDlNOKU6fWCmkCbroPXe0vpip72zkFCtYxO4NTQY0kVaKVyFpUbFbxN3oabYTmaty3eE2yQDDAmJeZiVyEE7K7E0vnW9KpiJypFPFoft52Dqr3BTB8197gHPEMXgeP5gYkjJxVEfJZiZVco6p41JUr0CzD2dPun6pSLOO8NCkx3bWNKsL1DA7CR6qX/o2oOsd821N+0tn+8oc6x0rnhetaR0442NAGzxna4jTkUe9jwAK4aU7nKQxqNn/wOw1K2qT7uhsVMwIDAQAB".
```

The authenticator on the other side receive the record split into three,

`$ resolver -t TXT default._domainkey.example.com`
```
= options: &{sqtype:TXT sqclass:IN nameserver:udp://127.0.0.1 insecure:false qname:default._domainkey.example.com qtype:16 qclass:1}
= resolv.conf: &{Domain:localhost Search:[] NameServers:[127.0.0.1] NDots:1 Timeout:5 Attempts:2 OptMisc:map[]}
> Lookup default._domainkey.example.com at 127.0.0.1:53
< From: 127.0.0.1:53
> Header: {ID:2136 IsQuery:false Op:0 IsAA:false IsTC:false IsRD:true IsRA:true RCode:0 QDCount:1 ANCount:3 NSCount:0 ARCount:0}
> Question: &{Name:default._domainkey.example.com Type:TXT}
> Status: OK
> Answer #1:
>> Resource record: {Name:default._domainkey.example.com Type:16 Class:1 TTL:1822 rdlen:143}
>> RDATA: YkjJxVEfJZiZVco6p41JUr0CzD2dPun6pSLOO8NCkx3bWNKsL1DA7CR6qX/o2oOsd821N+0tn+8oc6x0rnhetaR0442NAGzxna4jTkUe9jwAK4aU7nKQxqNn/wOw1K2qT7uhsVMwIDAQAB
> Answer #2:
>> Resource record: {Name:default._domainkey.example.com Type:16 Class:1 TTL:1822 rdlen:253}
>> RDATA: p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAqrXzI8BMAv3rTYU9FA4F1m2aLyT7JF8qnhTuqWibR/X55ZxoUX8fceXkRbM03tgn+1UWo5mbNN5siLPDlNOKU6fWCmkCbroPXe0vpip72zkFCtYxO4NTQY0kVaKVyFpUbFbxN3oabYTmaty3eE2yQDDAmJeZiVyEE7K7E0vnW9KpiJypFPFoft52Dqr3BTB8197gHPEMXgeP5g
> Answer #3:
>> Resource record: {Name:default._domainkey.example.com Type:16 Class:1 TTL:1822 rdlen:26}
>> RDATA: v=DKIM1; k=rsa; s=email;
```

When authenticator combine the record the value its got is,

```
YkjJxVEfJZiZVco6p41JUr0CzD2dPun6pSLOO8NCkx3bWNKsL1DA7CR6qX/o2oOsd821N+0tn+8oc6x0rnhetaR0442NAGzxna4jTkUe9jwAK4aU7nKQxqNn/wOw1K2qT7uhsVMwIDAQABp=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAqrXzI8BMAv3rTYU9FA4F1m2aLyT7JF8qnhTuqWibR/X55ZxoUX8fceXkRbM03tgn+1UWo5mbNN5siLPDlNOKU6fWCmkCbroPXe0vpip72zkFCtYxO4NTQY0kVaKVyFpUbFbxN3oabYTmaty3eE2yQDDAmJeZiVyEE7K7E0vnW9KpiJypFPFoft52Dqr3BTB8197gHPEMXgeP5gv=DKIM1; k=rsa; s=email;
```

**Solution**: Generate keys with 1024 bits length (or less than 2048 bits) to make it fit into 255 chars on DNS TXT record.

## Notes

While you are about to fight spam and increase people's trust in your server, you might want to take a look at [Sender Policy Framework](https://en.wikipedia.org/wiki/Sender_Policy_Framework), which basically means adding a DNS Record stating which servers are authorized to send email for your domain.

## See also

- [DKIM INspector](https://dmarcian.com/dkim-inspector/)
- [DKIM signature test via email.](https://www.appmaildev.com/en/dkim)
