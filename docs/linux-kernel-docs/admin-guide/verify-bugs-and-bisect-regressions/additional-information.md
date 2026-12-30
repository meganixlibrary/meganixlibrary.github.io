---
title: "How to verify bugs and bisect regressions: Additional information"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/verify-bugs-and-bisect-regressions.html#additional-information"
license: "GPL-2.0-or-later OR CC-BY-4.0"
part_of: "admin-guide/verify-bugs-and-bisect-regressions.md"
---

# How to verify bugs and bisect regressions: Additional information

## Build kernels on a different machine

To compile kernels on another system, slightly alter the step-by-step guide's instructions:

- Start following the guide on the machine where you want to install and test the kernels later.

- After executing 'Boot into the working kernel and briefly use the apparently broken feature', save the list of loaded modules to a file using `lsmod > ~/test-machine-lsmod`. Then locate the build configuration for the running kernel (see '[Start defining the build configuration for your kernel](reference-section-for-the-step-by-step-guide.md#start-defining-the-build-configuration-for-your-kernel)' for hints on where to find it) and store it as '~/test-machine-config-working'. Transfer both files to the home directory of your build host.

- Continue the guide on the build host (e.g. with 'Ensure to have enough free space for building [...]').

- When you reach 'Start preparing a kernel build configuration[...]': before running `make olddefconfig` for the first time, execute the following command to base your configuration on the one from the test machine's 'working' kernel:

  ```
  cp ~/test-machine-config-working ~/linux/.config
  ```

- During the next step to 'disable any apparently superfluous kernel modules' use the following command instead:

  ```
  yes '' | make localmodconfig LSMOD=~/lsmod_foo-machine localmodconfig
  ```

- Continue the guide, but ignore the instructions outlining how to compile, install, and reboot into a kernel every time they come up. Instead build like this:

  ```
  cp ~/kernel-config-working .config
  make olddefconfig &&
  make -j $(nproc --all) targz-pkg
  ```

  This will generate a gzipped tar file whose name is printed in the last line shown; for example, a kernel with the kernelrelease identifier '6.0.0-rc1-local-g928a87efa423' built for x86 machines usually will be stored as '~/linux/linux-6.0.0-rc1-local-g928a87efa423-x86.tar.gz'.

  Copy that file to your test machine's home directory.

- Switch to the test machine to check if you have enough space to hold another kernel. Then extract the file you transferred:

  ```
  sudo tar -xvzf ~/linux-6.0.0-rc1-local-g928a87efa423-x86.tar.gz -C /
  ```

  Afterwards [generate the initramfs and add the kernel to your boot loader's configuration](reference-section-for-the-step-by-step-guide.md#put-the-kernel-in-place); on some distributions the following command will take care of both these tasks:

  ```
  sudo /sbin/installkernel 6.0.0-rc1-local-g928a87efa423 /boot/vmlinuz-6.0.0-rc1-local-g928a87efa423
  ```

  Now reboot and ensure you started the intended kernel.

This approach even works when building for another architecture: just install cross-compilers and add the appropriate parameters to every invocation of make (e.g. `make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- [...]`).

## Additional reading material

- The [man page for 'git bisect'](https://git-scm.com/docs/git-bisect) and [fighting regressions with 'git bisect'](https://git-scm.com/docs/git-bisect-lk2009.html) in the Git documentation.
- [Working with git bisect](https://nathanchance.dev/posts/working-with-git-bisect/) from kernel developer Nathan Chancellor.
- [Using Git bisect to figure out when brokenness was introduced](http://webchick.net/node/99).
- [Fully automated bisecting with 'git bisect run'](https://lwn.net/Articles/317154).
