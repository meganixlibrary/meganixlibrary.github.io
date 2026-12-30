---
title: "Mbrola"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mbrola"
license: "GFDL-1.3-or-later"
categories: ["Accessibility"]
revision: 782387
updated: "2023-07-03"
---

# Mbrola

[mbrola](https://github.com/numediart/MBROLA/) is a non-free [phonemes-to-audio](https://es.scribd.com/document/234749453/White-Paper-Demystifying-Speech-Recognition-by-Charles-Corfield-July2012) program to use with text-to-speech applications. It is free to use for non-commercial, non-military applications.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [mbrola](https://aur.archlinux.org/packages/mbrola/) (AUR) package.

### Add voices

Packages named [mbrola-voices-xxx](https://aur.archlinux.org/packages?K=mbrola-voices) are available in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

## Testing

Once you have installed the wanted voice(s) go to the directory of the installed language:

```
$ cd /usr/share/mbrola/us1/
```

then list the test files:

```
$ ls test/
```

If there are no test files for this language, try with another language or skip to [#Install a text-to-phonemes program](Mbrola.md#install-a-text-to-phonemes-program).

Else choose a test file (files with *.pho* extension) and try:

```
$ mbrola ./us1 ./test/mbrola.pho ~/test.wav; aplay ~/test.wav; rm ~/test.wav
```

If the installation worked ok, you should hear the voice now.

Note that we this test did not give a text file to *mbrola* but a phoneme file. To make it a text-to-speech system, see below.

## Install a text-to-phonemes program

To obtain a full TTS system we need a text-to-phonemes program compatible with mbrola: [List of TTS programs compatible with mbrola](http://tcts.fpms.ac.be/synthesis/mbrola.html).
