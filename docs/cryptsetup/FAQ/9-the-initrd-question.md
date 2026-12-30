---
title: "Frequently Asked Questions Cryptsetup/LUKS: 9. The Initrd question"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#9-the-initrd-question"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 9. The Initrd question

## 9.1 My initrd is broken with cryptsetup

That is not nice! However the initrd is supplied by your distribution, not by the cryptsetup project and hence you should complain to them. We cannot really do anything about it.

## 9.2 CVE-2016-4484 says cryptsetup is broken!

Not really. It says the initrd in some Debian versions have a behavior that under some very special and unusual conditions may be considered a vulnerability.

What happens is that you can trick the initrd to go to a rescue-shell if you enter the LUKS password wrongly in a specific way. But falling back to a rescue shell on initrd errors is a sensible default behavior in the first place. It gives you about as much access as booting a rescue system from CD or USB-Stick or as removing the disk would give you. So this only applies when an attacker has physical access, but cannot boot anything else or remove the disk. These will be rare circumstances indeed, and if you rely on the default distribution initrd to keep you safe under these circumstances, then you have bigger problems than this somewhat expected behavior.

The CVE was exaggerated and should not be assigned to upstream cryptsetup in the first place (it is a distro specific initrd issue). It was driven more by a try to make a splash for self-aggrandizement, than by any actual security concerns. Ignore it.

## 9.3 How do I do my own initrd with cryptsetup?

Note: The instructions here apply to an initrd in initramfs format, not to an initrd in initrd format. The latter is a filesystem image, not a cpio-archive, and seems to not be widely used anymore.

It depends on the distribution. Below, I give a very simple example and step-by-step instructions for Debian. With a bit of work, it should be possible to adapt this to other distributions. Note that the description is pretty general, so if you want to do other things with an initrd it provides a useful starting point for that too.

1)  Unpacking an existing initrd to use as template

A Linux initrd is in gzip'ed cpio format. To unpack it, use something like this:

```
mkdir tmp; cd tmp; cat ../initrd | gunzip | cpio -id
```

After this, you have the full initrd content in tmp/

2)  Inspecting the init-script

The init-script is the only thing the kernel cares about. All activity starts there. Its traditional location is /sbin/init on disk, but /init in an initrd. In an initrd unpacked as above it is tmp/init.

While init can be a binary despite usually being called "init script", in Debian the main init on the root partition is a binary, but the init in the initrd (and only that one is called by the kernel) is a script and starts like this:

```
#!/bin/sh
....
```

The "sh" used here is in tmp/bin/sh as just unpacked, and in Debian it currently is a busybox.

3)  Creating your own initrd

The two examples below should give you most of what is needed. This is tested with LUKS1 and should work with LUKS2 as well.

Here is a really minimal example. It does nothing but set up some things and then drop to an interactive shell. It is perfect to try out things that you want to go into the init-script.

```
#!/bin/sh
export PATH=/sbin:/bin  
[ -d /sys ] || mkdir /sys
[ -d /proc ] || mkdir /proc
[ -d /tmp ] || mkdir /tmp
mount -t sysfs -o nodev,noexec,nosuid sysfs /sys
mount -t proc -o nodev,noexec,nosuid proc /proc
echo "initrd is running, starting BusyBox..."
exec /bin/sh --login
```

Here is an example that opens the first LUKS-partition it finds with the hard-coded password "test2" and then mounts it as root-filesystem. This is intended to be used on an USB-stick that after boot goes into a safe, as it contains the LUKS-passphrase in plain text and is not secure to be left in the system. The script contains debug-output that should make it easier to see what is going on. Note that the final hand-over to the init on the encrypted root-partition is done by "exec switch_root /mnt/root /sbin/init", after mounting the decrypted LUKS container with "mount /dev/mapper/c1 /mnt/root". The second argument of switch_root is relative to the first argument, i.e. the init started with this command is really /mnt/sbin/init before switch_root runs.

```
#!/bin/sh
export PATH=/sbin:/bin
[ -d /sys ] || mkdir /sys
[ -d /proc ] || mkdir /proc
[ -d /tmp ] || mkdir /tmp
mount -t sysfs -o nodev,noexec,nosuid sysfs /sys
mount -t proc -o nodev,noexec,nosuid proc /proc
echo "detecting LUKS containers in sda1-10, sdb1-10"; sleep 1
for i in a b
do
  for j in 1 2 3 4 5 6 7 8 9 10
  do
    sleep 0.5
    d="/dev/sd"$i""$j
    echo -n $d
    cryptsetup isLuks $d >/dev/null 2>&1
    r=$?
    echo -n "  result: "$r""
    # 0 = is LUKS, 1 = is not LUKS, 4 = other error
    if expr $r = 0 > /dev/null
    then
      echo "  is LUKS, attempting unlock"
      echo -n "test2" | cryptsetup luksOpen --key-file=- $d c1
      r=$?
      echo "  result of unlock attempt: "$r""
      sleep 2
      if expr $r = 0 > /dev/null
      then
        echo "*** LUKS partition unlocked, switching root *** 
        echo "    (waiting 30 seconds before doing that)"
        mount /dev/mapper/c1 /mnt/root
        sleep 30
        exec switch_root /mnt/root /sbin/init
      fi
    else
      echo "  is not LUKS"
    fi
  done
done
echo "FAIL finding root on LUKS, loading BusyBox..."; sleep 5
exec /bin/sh --login
```

4)  What if I want a binary in the initrd, but libraries are missing?

That is a bit tricky. One option is to compile statically, but that does not work for everything. Debian puts some libraries into lib/ and lib64/ which are usually enough. If you need more, you can add the libraries you need there. That may or may not need a configuration change for the dynamic linker "ld" as well. Refer to standard Linux documentation on how to add a library to a Linux system. A running initrd is just a running Linux system after all, it is not special in any way.

5)  How do I repack the initrd?

Simply repack the changed directory. While in tmp/, do the following:

```
find . | cpio --create --format='newc' | gzip > ../new_initrd
```

Rename "new_initrd" to however you want it called (the name of the initrd is a kernel-parameter) and move to /boot. That is it.
