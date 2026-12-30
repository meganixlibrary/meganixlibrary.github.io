---
title: "Vagrant"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Vagrant"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 871025
updated: "2026-04-11"
---

# Vagrant

**Related articles**

- [Docker](Docker.md)
- [KVM](KVM.md)
- [Libvirt](Libvirt.md)
- [VirtualBox](VirtualBox.md)

[Vagrant](https://www.vagrantup.com) is a tool for managing and configuring virtualised development environments.

Vagrant has a concept of 'providers', which map to the virtualisation engine and its API. The most popular and well-supported provider is Virtualbox; [plugins](Vagrant.md#plugins) exist for `libvirt`, `lxc`, `vmware` and more.

Vagrant uses a mostly declarative `Vagrantfile` to define virtualised machines. A single Vagrantfile can define multiple machines.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [vagrant](https://aur.archlinux.org/packages/vagrant/) (AUR) package.

## Configuration

Vagrant is configured with [environment variables](Environment_variables.md). See the full list of options in [the official documentation](https://developer.hashicorp.com/vagrant/docs/other/environmental-variables).

For example, to change the location where vagrant stores its "potentially large" files, set `VAGRANT_HOME` to a suitable directory. (The default is `~/.vagrant.d`).

## Plugins

Vagrant has a middleware architecture providing support for powerful [plugins](https://www.vagrantup.com/docs/plugins/).

Plugins can be installed with Vagrant's built-in plugin manager. You can specify multiple plugins to install:

```
$ vagrant plugin install vagrant-vbguest vagrant-share
```

### vagrant-libvirt

> **Note:** The [libvirt](Libvirt.md) plugin is not compatible with the [ruby](Ruby.md) gems as currently shipped with the [vagrant](https://aur.archlinux.org/packages/vagrant/) (AUR) package in the Arch repos (which are up-to-date). This might cause an error such as `Vagrant failed to properly resolve required dependencies`.
>
> An alternative in order to use this plugin without such issues, is to use the container image via either Podman or Docker, as shown in the official documentation [\[1\]](https://vagrant-libvirt.github.io/vagrant-libvirt/installation.html#docker--podman).
>
> > **Note:** It appears to have been fixed (at least as of vagrant 2.4.5-1)

This plugin adds a [libvirt](Libvirt.md) provider to Vagrant. [libvirt](Libvirt.md) and related packages (e.g. [QEMU](QEMU.md)) must be installed and configured before using the provider.

To install the plugin, make sure [base-devel](https://archlinux.org/packages/?name=base-devel) is installed and `libvirtd.service` has been [started](Help/Reading.md#control-of-systemd-units). Then run

```
$ vagrant plugin install vagrant-libvirt
```

Once the plugin is installed, the `libvirt` provider will be available:

```
$ vagrant up --provider=libvirt
```

If you have issues with dependency mismatch, the following environment variable can be set to ignore gem versions.

```
export VAGRANT_DISABLE_STRICT_DEPENDENCY_ENFORCEMENT=1
```

If you have issues building ruby-libvirt, try the following (replace lib with lib64 as needed):

```
$ CONFIGURE_ARGS='with-ldflags=-L/opt/vagrant/embedded/lib with-libvirt-include=/usr/include/libvirt with-libvirt-lib=/usr/lib' \
   GEM_HOME=~/.vagrant.d/gems \
   GEM_PATH=$GEM_HOME:/opt/vagrant/embedded/gems \
   PATH=/opt/vagrant/embedded/bin:$PATH \
       vagrant plugin install vagrant-libvirt
```

See [\[2\]](https://vagrant-libvirt.github.io/vagrant-libvirt/installation.html#arch) for more troubleshooting.

### vagrant-lxc

First install [lxc](https://archlinux.org/packages/?name=lxc) from the official repositories, then:

```
$ vagrant plugin install vagrant-lxc
```

Next, configure lxc as directed in the [official repository](https://github.com/fgrehm/vagrant-lxc/wiki/Usage-on-Arch-Linux-hosts). The plugin can now be used with a `Vagrantfile` like so:

> **This article or section needs expansion.** **Reason:** This uses some arbitrary image. Link to a transparent repository or instructions how to build a custom image should be added. (Discuss in [Talk:Vagrant](https://wiki.archlinux.org/title/Talk:Vagrant))

```
VAGRANTFILE_API_VERSION = "2"

Vagrant.configure("2") do |config|

    config.vm.define "main" do |config|
        config.vm.box = 'http://bit.ly/vagrant-lxc-wheezy64-2013-10-23'

        config.vm.provider :lxc do |lxc|
            lxc.customize 'cgroup.memory.limit_in_bytes', '512M'
        end

        config.vm.provision :shell do |shell|
            shell.path = 'provision.sh'
        end
    end
end
```

The `provision.sh` file should be a shell script beside the `Vagrantfile`. Do whatever setup is appropriate; for example, to remove puppet, which is packaged in the above box:

```
rm /etc/apt/sources.list.d/puppetlabs.list
apt-get purge -y puppet facter hiera puppet-common puppetlabs-release ruby-rgen
```

## Provisioning

*Provisioners* allow you to automatically install software, alter and automate configurations as part of the vagrant up process. The most common provisioner is [puppet](https://archlinux.org/packages/?name=puppet).

## Base Boxes for Vagrant

Here is a list of places to get all sorts of vagrant base boxes for different purposes: development, testing, or even production.

- A well maintained up-to-date [Arch Linux x86_64](https://github.com/terrywang/vagrantboxes/blob/master/archlinux-x86_64.md) base box for Vagrant.

- [Vagrant Cloud](https://vagrantcloud.com/) is HashiCorp's official site for Vagrant boxes. You can browse user-submitted boxes or upload your own. A single Vagrant Cloud box can support multiple providers with versioning.

- [vagrantbox.es](http://vagrantbox.es/)—A List of vagrant base boxes. Initiated by Gareth Rushgrove [@garethr](https://twitter.com/garethr) hosted on Heroku using Nginx. See the story here: [The Vagrantbox.es Story](https://www.morethanseven.net/2012/07/01/The-vagrantbox.es-story/).

- [Bento](https://github.com/opscode/bento) is a project that encapsulates Packer templates for building Vagrant base boxes. A subset of templates are built and published to the [bento org](https://app.vagrantup.com/bento) on Vagrant Cloud.

- [Puppet Labs Vagrant Boxes](http://puppet-vagrant-boxes.puppetlabs.com/)—Pre-rolled vagrant boxes, ready for use. Made by the folks at Puppet Labs.

- [Vagrant Ubuntu Cloud Images](https://cloud-images.ubuntu.com/vagrant/)—It has been there since Jan, 2013. For some reason Canonical has NOT officially promoted it yet, may be still in beta. Remember these are vanilla images, NOT very useful without Chef or Puppet.

- [packer-arch project on Github](https://github.com/elasticdog/packer-arch) provides configuration files to build light Arch Linux Vagrant images from the official iso image, using [packer](https://archlinux.org/packages/?name=packer).

## Troubleshooting

### No ping between host and vagrant box (host-only networking)

Sometimes there are troubles with host-only networking not functioning. Host have no ip on vboxnet interface, host cannot ping vagrant boxes and cannot be pinged from them. This is solved by installing good old [net-tools](https://archlinux.org/packages/?name=net-tools) as mentioned in [this thread](https://bbs.archlinux.org/viewtopic.php?pid=1178607#p1178607) by kevin1024

### Virtual machine is not network accessible from the Arch host OS

As of version 1.8.4, Vagrant appears to use the deprecated `route` command to configure routing to the virtual network interface which bridges to the virtual machine(s). If `route` is not installed, you will not be able to access the virtual machine from the host OS due to the lack of suitable route. The solution, as mentioned above, is to install the [net-tools](https://archlinux.org/packages/?name=net-tools) package, which includes the route command.

### 'vagrant up' hangs on NFS mounting (Mounting NFS shared folders...)

Installing [nfs-utils](https://archlinux.org/packages/?name=nfs-utils) package may solve this problem.

Make sure the connection is not blocked by [iptables](https://archlinux.org/packages/?name=iptables) or [nftables](https://archlinux.org/packages/?name=nftables). If you are using [libvirt](Libvirt.md) along with [firewalld](Firewalld.md), enable `nfs` (`nfs3`), `rpc-bind` and `mountd` for the libvirt zone.

### Mounting NFS shared folders: mount.nfs: requested NFS version or transport protocol is not supported

[Install](Help/Reading.md#installation-of-packages) the [nfs-utils](https://archlinux.org/packages/?name=nfs-utils) package. Enable (v3 and) UDP support by editing `/etc/nfs.conf` and uncommenting the following lines:

```
[nfsd]
vers3=y
udp=y
```

[Restart](Help/Reading.md#control-of-systemd-units) `nfs-server.service` to apply the changes immediately.

### Error starting network 'default': internal error: Failed to initialize a valid firewall backend

Most likely the firewall dependencies were not installed. [Install](Help/Reading.md#installation-of-packages) the [iptables](https://archlinux.org/packages/?name=iptables) and [dnsmasq](https://archlinux.org/packages/?name=dnsmasq) packages and [restart](Help/Reading.md#control-of-systemd-units) the `libvirtd.service` unit.

### Unable to ssh to vagrant guest

Check that virtualization is enabled in your BIOS. Because vagrant reports that the vm guest is booted, you would think that all was well with virtualization, but some vagrant boxes (e.g. tantegerda1/archlinux) allow you to get all the way to the ssh stage before the lack of cpu virtualization capabilities bites you.

### Could not get preferred machine for domain

```
Error while creating domain: Error saving the server: Call to virDomainDefineXML failed: could not get preferred machine for domain
```

Check that virtualization is enabled in your BIOS.

## See also

- [official Vagrant documentation](https://www.vagrantup.com/docs)
- [Wikipedia:Vagrant (software)](https://en.wikipedia.org/wiki/Vagrant_%28software%29)
