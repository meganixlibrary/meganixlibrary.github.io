---
title: "NixOS friendly hosters"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_friendly_hosters"
license: "MIT"
updated: "2026-10-26"
revision: 35259
categories: ["Server", "Community", "Deployment", "Lists"]
aliases: ["Install NixOS on Linode"]
---

# NixOS friendly hosters

| | |
|---|---|
| **1st class NixOS support** | |
| **[GandiCloud VPS](https://www.gandi.net/en/cloud/vps)** | Start a NixOS server with a single command or by few clicks in the web UI: it is a provided and supported server image. |
| **[Rackzar.com](https://rackzar.com)** | South African Hosting Provider offering NixOS on all VPS plans as a drop down OS during checkout. |
| **[servinga](https://servinga.com)** | When ordering or configuring, the "Manual Install (Advanced)" option includes NixOS for servers with 4G of ram or more. Installation is done through a web-based console. |
| **[vpsFree.cz](https://vpsfree.org)** | A non-profit association providing free as in freedom VPS services for its members. NixOS is available in the registration form and administration interface. See [NixOS at kb.vpsfree.org](https://kb.vpsfree.org/manuals/distributions/nixos) for more information. See [nixops example](https://github.com/vpsfreecz/example-nixops-deployment) on howto setup a server using nix 2.7 and nixops 2.0. |
| **[Hostinger VPS](https://www.hostinger.com/vps/nixos-hosting)** | NixOS is offered as a supported OS template on KVM VPS plans. See the [list of available VPS operating systems](https://www.hostinger.com/support/1583571-what-are-the-available-operating-systems-for-vps-at-hostinger/) |
| **[Greybull](https://greybull.cloud/vps/nixos)** | Current version of NixOS is offered as a template on VPS plans. |
| **[Fyra Stack](https://fyrastack.com/)** | Open Source Chicago Hosting Provider offering NixOS on all VPS plans. |
| **Support NixOS via custom ISO** | |
| **[BuyVM](https://buyvm.net/)** | BuyVM no longer provides first party support for NixOS. You can install NixOS using the custom ISO functionality, however the resulting install will need some form of static IP configuration. |
| **[Hetzner Online](https://www.hetzner.de/)** | From Hetzner's rescue image one can boot into the nixos installer using a custom [kexec](https://github.com/nix-community/nixos-images) image. The installation can be fully automated using [nixos-anywhere](https://github.com/numtide/nixos-anywhere). Hetzner also provides an [interface](https://wiki.hetzner.de/index.php/LARA/en#Installing_an_OS) to upload your own ISO-images. Also here you may want to build your own iso-image, which has openssh with ssh keys due the lack of a remote console. An easier method to install NixOS on Hetzner, is to use the existing integration into [NixOps](https://nixos.org/nixops/manual/#idm140737318364240). Also see [Install NixOS on Hetzner Online](Install_NixOS_on_Hetzner_Online.md) for future information |
| **[Hetzner Cloud](https://www.hetzner.com/cloud)** | Hetzner Cloud has NixOS ISO images that can be mounted on a running instance. When creating the VM, you have to choose a different initial distribution and than select the NixOS under "ISO images" in the VM instance page to reboot into the NixOS installer. An alternative approach is using [nixos-anywhere](https://github.com/numtide/nixos-anywhere) than can also use other Linux distributions as a base and convert them into NixOS installation. See also [Install NixOS on Hetzner Cloud](Install_NixOS_on_Hetzner_Cloud.md). |
| **[LiteServer](https://liteserver.nl/)** | NixOS ISO is available from the control panel. Also see [Install NixOS on Liteserver](Install_NixOS_on_Liteserver.md). |
| **[BandwagonHost](https://bandwagonhost.com)** | NixOS ISO is available from the control panel. |
| **[netcup](https://www.netcup.de/)** | NixOS ISO can be uploaded via FTP to be available in the server control panel. (in the SCP, navigate to: 'Media' → 'Images') See the [official netcup documentation](https://www.netcup-wiki.de/wiki/Server_Control_Panel_%28SCP%29#Eigene_DVDs). Step-by-step installation instruction can be found here: [NixOS on Netcup](https://ersocon.net/articles/setting-up-a-nixos-server-on-netcup~269ec969-fac2-4519-a177-3a79af31948d) (In English). [It may be necessary](https://logs.nix.samueldr.com/nixos/2018-04-13#1523647738-1523650704;)  to create a bios-boot partition for grub. |
| **[Online](https://www.online.net/)** | A NixOS ISO can be use with iDrac (Dell) or iLo (HP). You can upload your own iso or use [virtualmedia](https://virtualmedia.online.net/nixos/). You must have a Dell or HP server. Here is the [documentation](https://documentation.online.net/en/dedicated-server/operating-system/custom-install/start) if you don't know DRAC at Online. |
| **[Inception Hosting](https://inceptionhosting.com/)** | Inception hosting no longer provides first party support for NixOS. You can install NixOS using the custom ISO functionality |
| **[Linode](https://www.linode.com/)** | no longer provides first party support for NixOS. You can install NixOS using the custom ISO functionality. [Install and Configure NixOS on a Linode](https://www.linode.com/docs/tools-reference/custom-kernels-distros/install-nixos-on-linode) |
| **[RamNode](http://ramnode.com)** | RamNode  no longer provides first party support for NixOS. You can install NixOS using the custom ISO functionality. |
| **[Vultr](https://www.vultr.com/)** | Vultr  no longer provides first party support for NixOS. You can install NixOS using the custom ISO functionality. |
| **[PHP-Friends](https://php-friends.de)** | NixOS ISO is available from the control panel. |
| **[Cloud.co.za](https://cloud.co.za/)** | NixOS ISO is available from a drop-down menu option when selecting ISO image to mount a image for the CD-ROM device. You may also request their helpful support team to mount a specific ISO image. Using the graphical installation works best as you will need to set the static ip address, gateway and nameserver as provided to gain internet access. During the installation setup and you will configure your login to be password-less in order to access the server via the VNC console. On the first boot, to complete the configuration for the networking (hostname, static ip, gateway, nameservers, etc), the ssh access for your user and lastly remove the password-less login. |
| **Other means of installation** | |
| **[Amazon EC2](https://aws.amazon.com/ec2/)** | See [NixOS on Amazon EC2](Install_NixOS_on_Amazon_EC2.md) |
| **[DigitalOcean](https://www.digitalocean.com)** | [nixos-infect](https://github.com/elitak/nixos-infect) can be used to transform an existing installation into NixOS. This method will be also used in [NixOps](https://nixos.org/nixops/manual/#sec-deploying-to-digital-ocean). |
| **[Linode (Akamai Cloud)](https://www.linode.com/)** | [Linode Guide](https://www.linode.com/docs/guides/install-nixos-on-linode/). |
| **[Genesis Cloud](https://www.genesiscloud.com/)** | After unmounting `/boot`, [nixos-infect](https://github.com/elitak/nixos-infect) can be used to transform an existing Ubuntu 16.04 installation into NixOS. This process can be fully automated ([example](https://gist.github.com/fadenb/4267f71b858e590a789a1dbaad7b1d09)) when using the API by supplying the unmount and nixos-infect commands in a custom [startup_script](https://developers.genesiscloud.com/instances#create-an-instance). |
| **[Google Cloud Platform](https://cloud.google.com)** | See [Installing NixOS on GCE](Install_NixOS_on_GCE.md) |
| **[Online](https://www.online.net)** | See [Install NixOS on Online.Net](Install_NixOS_on_Online.Net.md) |
| **[Oracle Cloud](https://www.oracle.com/cloud/)** | See [Install NixOS on Oracle Cloud](Install_NixOS_on_Oracle_Cloud.md) |
| **[OVH](https://www.ovh.com) / [Kimsufi](https://www.kimsufi.com) / [So you Start](https://www.soyoustart.com)** | Blog posts for [OVH](https://web.archive.org/web/20210125195352/https://www.srid.ca/137ae172.html) and [SoYouStart](https://web.archive.org/web/20160829180041/http://aborsu.github.io/2015/09/26/Install%20NixOS%20on%20So%20You%20Start%20dedicated%20server/) |
| **[Rackspace](https://www.rackspace.com)** | See [Install NixOS on Rackspace Cloud Servers](Install_NixOS_on_Rackspace_Cloud_Servers.md) |
| **[Scaleway](https://www.scaleway.com)** | The `kexec` method (see [Install NixOS on Scaleway X86 Virtual Cloud Server](Install_NixOS_on_Scaleway_X86_Virtual_Cloud_Server.md))  works well, but bear in mind it only works with the 'virtual' class of servers, as they run under a hypervisor which attaches the disks before the kernel boots. The 'bare-metal' servers rely on a special Linux kernel booting to attach network `/dev/nbdX` drives which works only with Scaleway supplied images. There is a [image proposal](https://github.com/scaleway/image-proposals/issues/13) to add full NixOS support. |

## Hoster-agnostic means of installation

This section links to or explains methods that can be used on various providers. As always, with unsupported hosts and unsupported distributions, your mileage may vary.

Not all providers allow to upload custom images or provide NixOS images for installation. However there are a few ways to install NixOS anyhow. [nixos-in-place](https://github.com/jeaye/nixos-in-place) and [nixos-infect](https://github.com/elitak/nixos-infect) are generic approaches to install NixOS from an existing Linux.  Another approach is to use a kexec-based image as is done with [nixos-anywhere](https://github.com/nix-community/nixos-anywhere).  This also allows for changing the underlying filesystem. See [Install NixOS on a Server With a Different Filesystem](Install_NixOS_on_a_Server_With_a_Different_Filesystem.md).

See also the [NixOps](NixOps.md) project, which also provides interfaces to different cloud providers.
