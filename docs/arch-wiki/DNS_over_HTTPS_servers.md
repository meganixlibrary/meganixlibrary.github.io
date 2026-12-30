---
title: "DNS over HTTPS servers"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/DNS_over_HTTPS_servers"
license: "GFDL-1.3-or-later"
categories: ["Domain Name System", "Network configuration"]
revision: 876060
updated: "2026-05-22"
---

# DNS over HTTPS servers

**Related articles**

- [DNS over HTTPS](Domain_name_resolution.md#privacy-and-security)

> **This article or section needs expansion.** **Reason:** While this article focused on python-doh-proxy. which was removed for being unmaintained, for the DoH proxy with [bind](https://archlinux.org/packages/?name=bind) for the DNS server and [stunnel](Stunnel.md) for the DoT implementation, the general setup is the same whichever software you choose to use. Stubs have been added and it is my hope that the other package maintainers will contribute for their preferred software. Additionally, the flow of this article is a bit confusing and I will be providing some clean-up (beyond the initial commit) to describe the various configurations in more detail. (Discuss in [Talk:DNS over HTTPS servers](https://wiki.archlinux.org/title/Talk:DNS_over_HTTPS_servers))

DNS, since its inception, has been unencrypted on UDP/53, and later TCP/53, making it susceptible to snooping attacks. For additional information on the available protocols that can be used to address this vulnerability, see [Domain name resolution#Privacy and security](Domain_name_resolution.md#privacy-and-security). This article covers two of the three available protocols for DNS servers with the necessary proxy configuration to provide both DNS over HTTPS (DoH) and DNS over TLS (DoT). Multiple DoH utilities are available in the AUR including [coredns](https://aur.archlinux.org/packages/coredns/) (AUR), [dns-over-https](https://archlinux.org/packages/?name=dns-over-https) and [doh-proxy](https://aur.archlinux.org/packages/doh-proxy/) (AUR). Which of the available solutions is appropriate, depends on the needs of your network.

[coredns](https://aur.archlinux.org/packages/coredns/) (AUR) provides both a caching, non-authoritative DNS server, and DoH services (citation needed).

[dns-over-https](https://archlinux.org/packages/?name=dns-over-https), [doh-proxy](https://aur.archlinux.org/packages/doh-proxy/) (AUR) all provide an HTTP listener for proxying behind your existing HTTPS server, and a stub resolver to forward regular queries on UDP/53 to a secure DNS server. Additionally, [doh-proxy](https://aur.archlinux.org/packages/doh-proxy/) (AUR) provide a standalone HTTPS/2 server.

## DoH server/proxy software configuration

### coreDNS

> **This article or section is a candidate for merging with [CoreDNS#Configuration](CoreDNS.md#configuration).** **Notes:** CoreDNS has a dedicated article. (Discuss in [Talk:DNS over HTTPS servers](https://wiki.archlinux.org/title/Talk:DNS_over_HTTPS_servers))

[Install](Help/Reading.md#installation-of-packages) the [coredns](https://aur.archlinux.org/packages/coredns/) (AUR) package.

You can use coreDNS as DoH/DoT/gRPC DNS server and/or DoT proxy. Default configuration file should be located at `/etc/coredns/Corefile`.

The example of simple configuration file looks like this:

`/etc/coredns/Corefile`
```
protocol://domain:port {
    forward domain forward_to
    tls_servername domain_of_dot_server
    tls cert_path key_path
}
```

First string is listener, you can use next protocols: `dns://` for plain DNS protocol, `http://` for DNS over HTTPS, `tls://` for DNS over TLS and `grpc://` for gRPC (see [\[1\]](https://grpc.io/)). If you leave protocol empty (e.g. example.com:53), dns:// will be choosen as default. The `domain` is for matching queried domains, you can use specific one (e.g. dns: //example.com: 53) or use `.` (e.g. dns: //.: 53) to match all domains. And by `:port` you can set listening port, you can leave it empty and will be chosen 53 port.

`forward` string is for where DNS query will be forward. Use `.` for `domain` to match all domains. In `forward_to` set upstream DNS server where to send queries, you can specify `tls://` protocol for DoT server. If you using upstream DoT server, you need to set `tls_servername` for TLS negotiation.

`tls` string mandatory if you use DoH, DoT or gRPC protocols. Put here certificate and private key paths in given order.

Example of configuration simple DoT proxy listening 53 port and using Cloudflare DoT server

`/etc/coredns/Corefile`
```
. {
    forward . tls://1.1.1.1 {
        tls_servername cloudflare-dns.com 
    }
}
```

Also, you can use several instances and forward plugins:

`/etc/coredns/Corefile`
```
https://.:443 {
    forward . 127.0.0.1 {
    forward example1.com 8.8.8.8
    tls cert.pem key.pem
}

tls://example2.com:853 {
    tls cert.pem key.pem
    forward . tls://9.9.9.9 {
        tls_servername dns.quad9.net
    }
}
```

[Start/enable](Help/Reading.md#control-of-systemd-units) the `coredns.service` unit.

### doh-proxy

> **This article or section needs expansion.** **Reason:** please use the first argument of the template to provide a brief explanation. (Discuss in [Talk:DNS over HTTPS servers](https://wiki.archlinux.org/title/Talk:DNS_over_HTTPS_servers))

## Standalone DNS server configuration

### BIND

> **This article or section is a candidate for merging with [BIND#Configuration](BIND.md#configuration).** **Notes:** BIND has a dedicated article. (Discuss in [Talk:DNS over HTTPS servers](https://wiki.archlinux.org/title/Talk:DNS_over_HTTPS_servers))

BIND 9.18 natively supports serving both DNS over HTTPS and DNS over TLS. See [BIND#Configuration](BIND.md#configuration) for details.

#### As resolver, with TLS proxy

Typical: If using ISC bind as the current DNS provider, and you will be providing both forwarding services for legacy clients and DoH to modern clients, you will likely want to configure named to forward all non-local queries to your stub resolver, comment out any forwarding lines to forward to the stub resolver (omit forward only if you would like to fall back to roots):

`/etc/named.conf`
```
options {
...
    //forwarders { 8.8.8.8; 8.8.4.4; };
    forwarders { 127.0.0.1 port 54; };
    forward only;
...
};
...
```

> **This article or section is out of date.** **Reason:** BIND supports forwarding using DNS over TLS. (Discuss in [Talk:DNS over HTTPS servers#stunnel](https://wiki.archlinux.org/title/Talk:DNS_over_HTTPS_servers#stunnel))

If you want to forward to an external TLS proxy (via [stunnel](Stunnel.md)), do the same but use only TCP/54 (see stunnel configuration below):

`/etc/named.conf`
```
options {
...
    //forwarders { 8.8.8.8; 8.8.4.4; };
    forwarders { 127.0.0.1 port 54; };
    forward only;
...
};
...
server 127.0.0.1 {
    tcp-only yes;
};
...
```

Optional: If using ISC bind as the current DNS provider, and you will be providing both forwarding services for legacy clients and DoH to modern clients, you might want to configure named to listen on an alternate port, for example TCP|UDP/54, rather than the default of 53 so that your stub resolver will listen on the standard port. Comment out any existing 'listen' lines and add the following (omit the v6 line if not needed):

`/etc/named.conf`
```
...
    //listen-on { any; };
    listen-on port 54 { any; };
    listen-on-v6 port 54 { any; };
...
```

### Unbound

> **This article or section is a candidate for merging with [Unbound#Configuration](Unbound.md#configuration).** **Notes:** Unbound has a dedicated article. (Discuss in [Talk:DNS over HTTPS servers](https://wiki.archlinux.org/title/Talk:DNS_over_HTTPS_servers))

You can easily set up DoT server by adding to your configuration file port 853 to listening and specify certificate and key paths:

`/etc/unbound/unbound.conf`
```
server:
...
interface: 127.0.0.1@853
tls-service-pem: /etc/unbound/public.pem
tls-service-key: /etc/unbound/private.pem
...
```

DoH server setup is same as DoT, but needed port is 443:

`/etc/unbound/unbound.conf`
```
server:
...
interface: 127.0.0.1@443
tls-service-pem: /etc/unbound/public.pem
tls-service-key: /etc/unbound/private.pem
...
```

## Web server configuration

### Apache httpd proxy configuration

Configure a proxy in your primary httpd.conf or appropriate vhost listening on 443:

`/etc/httpd/conf/vhosts/yourhost.conf`
```
...
    ProxyPass /dns-query http://[127.0.0.1]:8080/dns-query
    ProxyPassReverse /dns-query http://[127.0.0.1]:8080/dns-query
...
```

### nginx proxy configuration

#### DoT Proxy

With Nginx stream module you can setup proxy to upstream DNS. Note that you can use local dns as well as third parties.

`/etc/nginx/nginx.conf`
```
...
stream {
    upstream dns {
        zone dns 64k;
        server 8.8.8.8:53;
    }
    
    server {
        listen 853 ssl;
        ssl_certificate /etc/nginx/ssl/certs/public.pem;
        ssl_certificate_key /etc/nginx/ssl/private/private.pem;
        proxy_pass dns;
    }
}
...
```

#### DoH Proxy

For DoH implementation you need for use additional NJS scripts. You need to get it [from this GitHub's page](https://github.com/TuxInvader/nginx-dns/tree/master/njs.d/), put it to `/etc/nginx/njs.d/` and be sure package [nginx-mod-njs](https://archlinux.org/packages/?name=nginx-mod-njs) is installed.

At first you need to setup stream service, which will be get DNS request from nginx's HTTP/2 service, process it with `js_filter` to find DNS packets and pass it to upstream DNS server.

`/etc/nginx/nginx.conf`
```
...
stream {
    upstream dns {
        zone dns 64k;
        server 1.1.1.1:53;
        
    server {
        listen 127.0.0.1:8053;
        js_filter doh_filter_request;
        proxy_ssl on;
        proxy_pass dns;
        }
}
...
```

Then, setup HTTP/2 service to listen DNS requests at URI /dns-query and relay them to stream service. Note that to a need change certificates to valid

`/etc/nginx/nginx.conf`
```
...
upstream dohloop {
   zone dohloop 64k;
   server 127.0.0.1:8053;
}

server {
    listen 443 ssl http2;
    ssl_certificate /etc/nginx/ssl/certs/public.pem;
    ssl_certificate_key /etc/nginx/ssl/private/private.pem;

    location /dns-query {
        proxy_http_version 1.0;
        proxy_pass http://dohloop;
   }
}
...
```

You can use both DoT and DoH services at same time, caching and multiple upstream DNS. For more examples see [these configuration files](https://github.com/TuxInvader/nginx-dns/tree/master/examples)

## DNS over TLS configuration via stunnel

> **This article or section is a candidate for merging with [stunnel#DNS over TLS](Stunnel.md).** **Notes:** Some info is provided on the main [stunnel](Stunnel.md) page. DNS over TLS is out of scope of this page. (Discuss in [Talk:DNS over HTTPS servers](https://wiki.archlinux.org/title/Talk:DNS_over_HTTPS_servers))

Configure stunnel to listen on TCP/853 for TLS connections, and forward to your local DNS provider:

`/etc/stunnel/conf.d/DoT.conf`
```
[dns]
accept = 853
connect = 127.0.0.1:53
cert = /etc/ssl/private/fullchain.pem
key = /etc/ssl/private/privkey.pem
```

Configure stunnel to listen on TCP/54 and forward to an upstream secure provider:

`/etc/stunnel/conf.d/DoT-Remote.conf`
```
[dnsovertls]
client = yes
accept = 54
connect = 10.10.10.1:853
verifyChain = yes
CAPath = /etc/ssl/certs
checkHost = <your_host_name>
```

## DNS over HTTPS server Docker images

See <https://hub.docker.com/r/satishweb/doh-server>.
