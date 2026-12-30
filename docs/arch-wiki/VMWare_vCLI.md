---
title: "VMWare vCLI"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/VMWare_vCLI"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 885927
updated: "2026-09-19"
---

# VMWare vCLI

**Related articles**

- [VMware](VMware.md)
- [VMware/Install Arch Linux as a guest](VMware/Install_Arch_Linux_as_a_guest.md)

The vCLI utilities make it possible to manage VMWare ESX servers (with the possibility of using vCenter). Even though Arch Linux is not one of the "supported platforms"; the installation process is relatively straightforward. We have a two method's of VMWare vCLI installation. It is a build package from AUR, or manually installation.

## Installation

[Install](Help/Reading.md#installation-of-packages) [vmware-vcli](https://aur.archlinux.org/packages/vmware-vcli/) (AUR).

Alternatively, the utilities can be installed manually.

### Manually

#### Download location

The utilities can be downloaded from [http://www.vmware.com/support/developer/vcli](https://www.vmware.com/support/developer/vcli) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-07-30—HTTP 404\]. Registration is mandatory. It seems that registration is not enough to download latest release from this link. It gives "Download is not available."

5.1 can be downloaded from here: <https://my.vmware.com/group/vmware/details?downloadGroup=VSP510-VCLI-510&productId=285>

#### Dependencies

vCLI has quite a few dependencies which can easily be managed via pacman: [e2fsprogs](https://archlinux.org/packages/?name=e2fsprogs) [openssl](https://archlinux.org/packages/?name=openssl) [libxml2](https://archlinux.org/packages/?name=libxml2) [perl](https://archlinux.org/packages/?name=perl) [perl-xml-sax](https://archlinux.org/packages/?name=perl-xml-sax) [perl-crypt-ssleay](https://aur.archlinux.org/packages/perl-crypt-ssleay/) (AUR) [perl-archive-zip](https://archlinux.org/packages/?name=perl-archive-zip) [perl-html-parser](https://archlinux.org/packages/?name=perl-html-parser) [perl-data-dump](https://archlinux.org/packages/?name=perl-data-dump) [perl-soap-lite](https://archlinux.org/packages/?name=perl-soap-lite) [perl-uri](https://archlinux.org/packages/?name=perl-uri) [perl-lwp-protocol-https](https://archlinux.org/packages/?name=perl-lwp-protocol-https) [perl-class-methodmaker](https://archlinux.org/packages/?name=perl-class-methodmaker) [perl-net-ssleay](https://archlinux.org/packages/?name=perl-net-ssleay) [perl-xml-libxml](https://archlinux.org/packages/?name=perl-xml-libxml).

#### Installation

Unpack the archive:

```
tar xzvf VMware-vSphere-CLI-5*.tar.gz
```

Change to the newly created directory:

```
cd vmware-vsphere-cli-distrib/
```

Open the file `vmware-install.pl` with your favorite editor. Change the following rules:

```
my $installed_ssl_version = '1.0.0';   # rule 5248
my $ssleay_installed = 1;              # rule 5250
my $OpenSSL_installed = 1;             # rule 5256
my $LibXML2_installed = 1;             # rule 5257
my $OpenSSL_dev_installed = 1;         # rule 5258
my $e2fsprogs_installed = 1;           # rule 5261 
my $e2fsprogs_version = '1.42';        # rule 5262
my $install_rhel55_local = 1;          # rule 5266
```

The next step is to configure a ftp and http proxy. These values are mandatory, even when you are not using a proxy (in which case you leave the values in a blank state):

```
export ftp_proxy=""
export http_proxy=""
```

Fire up the installation:

```
./vmware-install.pl 
```

Potential warnings about rpm and versions can be safely ignored.
