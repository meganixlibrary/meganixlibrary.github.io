---
title: "Haveged"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Haveged"
license: "GFDL-1.3-or-later"
categories: ["Cryptography"]
revision: 828318
updated: "2025-03-05"
---

# Haveged

**Related articles**

- [Rng-tools](Rng-tools.md)

> **This article or section is out of date.** **Reason:** Using the Haveged service is obsolete since kernel v5.6, see [haveged's README](https://github.com/jirka-h/haveged) and [\[1\]](https://github.com/jirka-h/haveged/issues/57#issuecomment-803705461)[\[2\]](https://github.com/jirka-h/haveged/commit/297bdf1fc52fc6f59d0495f911d4e594b4d29190). This page needs a rewrite to focus on the library and user space usage. (Discuss in [Talk:Haveged](https://wiki.archlinux.org/title/Talk:Haveged))

The [haveged project](https://www.issihosts.com/haveged/) is an attempt to provide an easy-to-use, unpredictable [random number generator](Random_number_generation.md) based upon an adaptation of the HAVEGE algorithm. Haveged was created to remedy low-entropy conditions in the Linux random device that can occur under some workloads, especially on headless servers.

> **Warning:** The quality of the generated entropy is not guaranteed and sometimes contested (see [LCE: Do not play dice with random numbers](https://lwn.net/Articles/525459/) and [Is it appropriate to use haveged as a source of entropy on virtual machines?](https://security.stackexchange.com/questions/34523/is-it-appropriate-to-use-haveged-as-a-source-of-entropy-on-virtual-machines)). Use it at your own risk or use it with a hardware based random number generator with the [rng-tools](https://archlinux.org/packages/?name=rng-tools) (see [#Alternative](Haveged.md#alternative) section)

## Installation

[Install](Help/Reading.md#installation-of-packages) the [haveged](https://archlinux.org/packages/?name=haveged) package.

[Start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `haveged.service`.

## List available entropy

> **This article or section is out of date.** **Reason:** The random pool is 256 now, always. See [Random number generation#Kernel built-in RNG](Random_number_generation.md#kernel-built-in-rng) (Discuss in [Talk:Haveged](https://wiki.archlinux.org/title/Talk:Haveged))

If you are not sure, whether you need haveged, run:

```
# cat /proc/sys/kernel/random/entropy_avail
```

This command shows you how much entropy your server has collected. If it is rather low (\<1000), you should probably install haveged. Otherwise cryptographic applications will [block](https://en.wikipedia.org/wiki/Blocking_%28computing%29) until there is enough entropy available, which eg. could result in slow wlan speed, if your server is a [Software access point](Software_access_point.md).

You should use this command again to verify how much haveged boosted your entropy pool after the installation.

## Alternative

Unless you have a specific reason to not trust any hardware random number generator on your system, you should try to use them with the [rng-tools](Rng-tools.md) first and if it turns out not to be enough (or if you do not have a hardware random number generator available), then use Haveged.

## Virtual machines

As discussed at [Is it appropriate to use haveged as a source of entropy on virtual machines?](https://security.stackexchange.com/questions/34523/is-it-appropriate-to-use-haveged-as-a-source-of-entropy-on-virtual-machines), it can be contested whether haveged provides quality entropy within a virtual environment. Haveged relies on the rdtsc instruction, which may be virtualized within a virtual machine resulting in lower quantity entropy. On some hypervisors, it is possible to disable the virtualization of rdtsc, which would in theory allow haveged to provide higher quality entropy.

## See also

- [Official website](https://www.issihosts.com/haveged)
- [DigitalOcean's article on haveged](https://www.digitalocean.com/community/tutorials/how-to-setup-additional-entropy-for-cloud-servers-using-haveged)
