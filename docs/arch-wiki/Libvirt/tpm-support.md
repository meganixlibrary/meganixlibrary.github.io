---
title: "libvirt: TPM support"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#TPM_support"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: TPM support

QEMU can provide a [Trusted Platform Module](../Trusted_Platform_Module.md) to the guest. This can be either a passthrough device, i.e. using a physical TPM in a virtual machines or an emulator. For using an emulator, the [swtpm](https://archlinux.org/packages/?name=swtpm) package has to be installed. It is possible to provide TPM versions 1.2 or 2.0 to the guest, but 2.0 requires the domain to use UEFI.

In its simplest form, to provide a useable TPM 2.0 for the guest machine with an emulator, the following block in the domain specification will work:

```
<tpm model='tpm-crb'>
  <backend type='emulator' version='2.0'/>
  <alias name='tpm0'/>
</tpm>
```

For additional information and options, please see the [libvirt documentation](https://libvirt.org/formatdomain.html#tpm-device) .
