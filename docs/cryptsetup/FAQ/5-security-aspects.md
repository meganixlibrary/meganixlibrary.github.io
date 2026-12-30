---
title: "Frequently Asked Questions Cryptsetup/LUKS: 5. Security Aspects"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#5-security-aspects"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 5. Security Aspects

## 5.1 How long is a secure passphrase?

This is just the short answer. For more info and explanation of some of the terms used in this item, read the rest of Section 5. The actual recommendation is at the end of this item.

First, passphrase length is not really the right measure, passphrase entropy is. If your passphrase is 200 times the letter "a", it is long but has very low entropy and is pretty insecure.

For example, a random lowercase letter (a-z) gives you 4.7 bit of entropy, one element of a-z0-9 gives you 5.2 bits of entropy, an element of a-zA-Z0-9 gives you 5.9 bits and a-zA-Z0-9!@#$%^&:-+ gives you 6.2 bits. On the other hand, a random English word only gives you 0.6...1.3 bits of entropy per character. Using sentences that make sense gives lower entropy, series of random words gives higher entropy. Do not use sentences that can be tied to you or found on your computer. This type of attack is done routinely today.

That said, it does not matter too much what scheme you use, but it does matter how much entropy your passphrase contains, because an attacker has to try on average

```
1/2 * 2^(bits of entropy in passphrase)
```

different passphrases to guess correctly.

Historically, estimations tended to use computing time estimates, but more modern approaches try to estimate cost of guessing a passphrase.

As an example, I will try to get an estimate from the numbers in <https://gist.github.com/epixoip/a83d38f412b4737e99bbef804a270c40> This thing costs 23kUSD and does 68Ghashes/sec for SHA1. This is in 2017.

Incidentally, my older calculation for a machine around 1000 times slower was off by a factor of about 1000, but in the right direction, i.e. I estimated the attack to be too easy. Nobody noticed ;-) On the plus side, the tables are now (2017) pretty much accurate.

More references can be found at the end of this document. Note that these are estimates from the defender side, so assuming something is easier than it actually is fine. An attacker may still have significantly higher cost than estimated here.

LUKS1 used SHA1 (since version 1.7.0 it uses SHA256) for hashing per default. We will leave aside the check whether a try actually decrypts a key-slot. I will assume a useful lifetime of the hardware of 2 years. (This is on the low side.) Disregarding downtime, the machine can then break

```
N = 68*10^9 * 3600 * 24 * 365 * 2 ~ 4*10^18
```

passphrases for EUR/USD 23k. That is one 62 bit passphrase hashed once with SHA1 for EUR/USD 23k. This can be parallelized, it can be done faster than 2 years with several of these machines.

For LUKS2, things look a bit better, as the advantage of using graphics cards is massively reduced. Using the recommendations below should hence be fine for LUKS2 as well and give a better security margin.

For plain dm-crypt (no hash iteration) this is it. This gives (with SHA1, plain dm-crypt default is ripemd160 which seems to be slightly slower than SHA1):

```
Passphrase entropy  Cost to break
60 bit              EUR/USD     6k
65 bit              EUR/USD   200K
70 bit              EUR/USD     6M
75 bit              EUR/USD   200M
80 bit              EUR/USD     6B
85 bit              EUR/USD   200B
...                      ...
```

For LUKS1, you have to take into account hash iteration in PBKDF2. For a current CPU, there are about 100k iterations (as can be queried with ''cryptsetup luksDump''.

The table above then becomes:

```
Passphrase entropy  Cost to break
50 bit              EUR/USD   600k
55 bit              EUR/USD    20M
60 bit              EUR/USD   600M
65 bit              EUR/USD    20B
70 bit              EUR/USD   600B
75 bit              EUR/USD    20T
...                      ...
```

Recommendation:

To get reasonable security for the next 10 years, it is a good idea to overestimate by a factor of at least 1000.

Then there is the question of how much the attacker is willing to spend. That is up to your own security evaluation. For general use, I will assume the attacker is willing to spend up to 1 million EUR/USD. Then we get the following recommendations:

Plain dm-crypt: Use > 80 bit. That is e.g. 17 random chars from a-z or a random English sentence of > 135 characters length.

LUKS1 and LUKS2: Use > 65 bit. That is e.g. 14 random chars from a-z or a random English sentence of > 108 characters length.

If paranoid, add at least 20 bit. That is roughly four additional characters for random passphrases and roughly 32 characters for a random English sentence.

## 5.2 Is LUKS insecure? Everybody can see I have encrypted data!

In practice it does not really matter. In most civilized countries you can just refuse to hand over the keys, no harm done. In some countries they can force you to hand over the keys if they suspect encryption. The suspicion is enough, they do not have to prove anything. This is for practical reasons, as even the presence of a header (like the LUKS header) is not enough to prove that you have any keys. It might have been an experiment, for example. Or it was used as encrypted swap with a key from /dev/random. So they make you prove you do not have encrypted data. Of course, if true, that is impossible and hence the whole idea is not compatible with fair laws. Note that in this context, countries like the US or the UK are not civilized and do not have fair laws.

As a side-note, standards for biometrics (fingerprint, retina, vein-pattern, etc.) are often different and much lower. If you put your LUKS passphrase into a device that can be unlocked using biometrics, they may force a biometric sample in many countries where they could not force you to give them a passphrase you solely have in your memory and can claim to have forgotten if needed (it happens). If you need protection on this level, make sure you know what the respective legal situation is, also while traveling, and make sure you decide beforehand what you will do if push comes to shove as they will definitely put you under as much pressure as they can legally apply.

This means that if you have a large set of random-looking data, they can already lock you up. Hidden containers (encryption hidden within encryption), as possible with Truecrypt, do not help either. They will just assume the hidden container is there and unless you hand over the key, you will stay locked up. Don't have a hidden container? Tough luck. Anybody could claim that.

Still, if you are concerned about the LUKS header, use plain dm-crypt with a good passphrase. See also Section 2, "What is the difference between "plain" and LUKS format?"

## 5.3 Should I initialize (overwrite) a new LUKS/dm-crypt partition?

If you just create a filesystem on it, most of the old data will still be there. If the old data is sensitive, you should overwrite it before encrypting. In any case, not initializing will leave the old data there until the specific sector gets written. That may enable an attacker to determine how much and where on the partition data was written. If you think this is a risk, you can prevent this by overwriting the encrypted device (here assumed to be named "e1") with zeros like this:

```
dd_rescue -w /dev/zero /dev/mapper/e1
```

or alternatively with one of the following more standard commands:

```
cat /dev/zero > /dev/mapper/e1
dd if=/dev/zero of=/dev/mapper/e1
```

## 5.4 How do I securely erase a LUKS container?

For LUKS, if you are in a desperate hurry, overwrite the LUKS header and key-slot area. For LUKS1 and LUKS2, just be generous and overwrite the first 100MB. A single overwrite with zeros should be enough. If you anticipate being in a desperate hurry, prepare the command beforehand. Example with /dev/sde1 as the LUKS partition and default parameters:

```
head -c 100000000 /dev/zero > /dev/sde1; sync
```

A LUKS header backup or full backup will still grant access to most or all data, so make sure that an attacker does not have access to backups or destroy them as well.

Also note that SSDs and also some HDDs (SMR and hybrid HDDs, for example) may not actually overwrite the header and only do that an unspecified and possibly very long time later. The only way to be sure there is physical destruction. If the situation permits, do both overwrite and physical destruction.

If you have time, overwrite the whole drive with a single pass of random data. This is enough for most HDDs. For SSDs or FLASH (USB sticks) or SMR or hybrid drives, you may want to overwrite the whole drive several times to be sure data is not retained. This is possibly still insecure as the respective technologies are not fully understood in this regard. Still, due to the anti-forensic properties of the LUKS key-slots, a single overwrite could be enough. If in doubt, use physical destruction in addition. Here is a link to some current research results on erasing SSDs and FLASH drives: <https://www.usenix.org/events/fast11/tech/full_papers/Wei.pdf>

Keep in mind to also erase all backups.

Example for a random-overwrite erase of partition sde1 done with dd_rescue:

```
dd_rescue -w /dev/urandom /dev/sde1
```

## 5.5 How do I securely erase a backup of a LUKS partition or header?

That depends on the medium it is stored on. For HDD and SSD, use overwrite with random data. For an SSD, FLASH drive (USB stick) hybrid HDD or SMR HDD, you may want to overwrite the complete drive several times and use physical destruction in addition, see last item. For re-writable CD/DVD, a single overwrite should be enough, due to the anti-forensic properties of the LUKS keyslots. For write-once media, use physical destruction. For low security requirements, just cut the CD/DVD into several parts. For high security needs, shred or burn the medium.

If your backup is on magnetic tape, I advise physical destruction by shredding or burning, after (!) overwriting. The problem with magnetic tape is that it has a higher dynamic range than HDDs and older data may well be recoverable after overwrites. Also write-head alignment issues can lead to data not actually being deleted during overwrites.

The best option is to actually encrypt the backup, for example with PGP/GnuPG and then just destroy all copies of the encryption key if needed. Best keep them on paper, as that has excellent durability and secure destruction is easy, for example by burning and then crushing the ashes to a fine powder. A blender and water also works nicely.

## 5.6 What about backup? Does it compromise security?

That depends. See item 6.7.

## 5.7 Why is all my data permanently gone if I overwrite the LUKS header?

Overwriting the LUKS header in part or in full is the most common reason why access to LUKS containers is lost permanently. Overwriting can be done in a number of fashions, like creating a new filesystem on the raw LUKS partition, making the raw partition part of a RAID array and just writing to the raw partition.

The LUKS1 header contains a 256 bit "salt" per key-slot and without that no decryption is possible. While the salts are not secret, they are key-grade material and cannot be reconstructed. This is a cryptographically strong "cannot". From observations on the cryptsetup mailing-list, people typically go though the usual stages of grief (Denial, Anger, Bargaining, Depression, Acceptance) when this happens to them. Observed times vary between 1 day and 2 weeks to complete the cycle. Seeking help on the mailing-list is fine. Even if we usually cannot help with getting back your data, most people found the feedback comforting.

If your header does not contain an intact key-slot salt, best go directly to the last stage ("Acceptance") and think about what to do now. There is one exception that I know of: If your LUKS1 container is still open, then it may be possible to extract the volume key from the running system. See Item "How do I recover the volume key from a mapped LUKS1 container?" in Section "Backup and Data Recovery".

For LUKS2, things are both better and worse. First, the salts are in a less vulnerable position now. But, on the other hand, the keys of a mapped (open) container are now stored in the kernel key-store, and while there probably is some way to get them out of there, I am not sure how much effort that needs.

## 5.8 What is a "salt"?

A salt is a random key-grade value added to the passphrase before it is processed. It is not kept secret. The reason for using salts is as follows: If an attacker wants to crack the password for a single LUKS container, then every possible passphrase has to be tried. Typically an attacker will not try every binary value, but will try words and sentences from a dictionary.

If an attacker wants to attack several LUKS containers with the same dictionary, then a different approach makes sense: Compute the resulting slot-key for each dictionary element and store it on disk. Then the test for each entry is just the slow unlocking with the slot key (say 0.00001 sec) instead of calculating the slot-key first (1 sec). For a single attack, this does not help. But if you have more than one container to attack, this helps tremendously, also because you can prepare your table before you even have the container to attack! The calculation is also very simple to parallelize. You could, for example, use the night-time unused CPU power of your desktop PCs for this.

This is where the salt comes in. If the salt is combined with the passphrase (in the simplest form, just appended to it), you suddenly need a separate table for each salt value. With a reasonably-sized salt value (256 bit, e.g.) this is quite infeasible.

## 5.9 Is LUKS secure with a low-entropy (bad) passphrase?

Short answer: yes. Do not use a low-entropy passphrase.

Note: For LUKS2, protection for bad passphrases is a bit better due to the use of Argon2, but that is only a gradual improvement.

Longer answer:\
This needs a bit of theory. The quality of your passphrase is directly related to its entropy (information theoretic, not thermodynamic). The entropy says how many bits of "uncertainty" or "randomness" are in you passphrase. In other words, that is how difficult guessing the passphrase is.

Example: A random English sentence has about 1 bit of entropy per character. A random lowercase (or uppercase) character has about 4.7 bit of entropy.

Now, if n is the number of bits of entropy in your passphrase and t is the time it takes to process a passphrase in order to open the LUKS container, then an attacker has to spend at maximum

```
attack_time_max = 2^n * t
```

time for a successful attack and on average half that. There is no way getting around that relationship. However, there is one thing that does help, namely increasing t, the time it takes to use a passphrase, see next FAQ item.

Still, if you want good security, a high-entropy passphrase is the only option. For example, a low-entropy passphrase can never be considered secure against a TLA-level (Three Letter Agency level, i.e. government-level) attacker, no matter what tricks are used in the key-derivation function. Use at least 64 bits for secret stuff. That is 64 characters of English text (but only if randomly chosen) or a combination of 12 truly random letters and digits.

For passphrase generation, do not use lines from very well-known texts (religious texts, Harry Potter, etc.) as they are too easy to guess. For example, the total Harry Potter has about 1'500'000 words (my estimation). Trying every 64 character sequence starting and ending at a word boundary would take only something like 20 days on a single CPU and is entirely feasible. To put that into perspective, using a number of Amazon EC2 High-CPU Extra Large instances (each gives about 8 real cores), this test costs currently about 50USD/EUR, but can be made to run arbitrarily fast.

On the other hand, choosing 1.5 lines from, say, the Wheel of Time, is in itself not more secure, but the book selection adds quite a bit of entropy. (Now that I have mentioned it here, don't use tWoT either!) If you add 2 or 3 typos and switch some words around, then this is good passphrase material.

## 5.10 What is "iteration count" and why is decreasing it a bad idea?

LUKS1:\
Iteration count is the number of PBKDF2 iterations a passphrase is put through before it is used to unlock a key-slot. Iterations are done with the explicit purpose to increase the time that it takes to unlock a key-slot. This provides some protection against use of low-entropy passphrases.

The idea is that an attacker has to try all possible passphrases. Even if the attacker knows the passphrase is low-entropy (see last item), it is possible to make each individual try take longer. The way to do this is to repeatedly hash the passphrase for a certain time. The attacker then has to spend the same time (given the same computing power) as the user per try. With LUKS1, the default is 1 second of PBKDF2 hashing.

Example 1: Lets assume we have a really bad passphrase (e.g. a girlfriends name) with 10 bits of entropy. With the same CPU, an attacker would need to spend around 500 seconds on average to break that passphrase. Without iteration, it would be more like 0.0001 seconds on a modern CPU.

Example 2: The user did a bit better and has 32 chars of English text. That would be about 32 bits of entropy. With 1 second iteration, that means an attacker on the same CPU needs around 136 years. That is pretty impressive for such a weak passphrase. Without the iterations, it would be more like 50 days on a modern CPU, and possibly far less.

In addition, the attacker can both parallelize and use special hardware like GPUs or FPGAs to speed up the attack. The attack can also happen quite some time after the luksFormat operation and CPUs can have become faster and cheaper. For that reason you want a bit of extra security. Anyways, in Example 1 your are screwed. In example 2, not necessarily. Even if the attack is faster, it still has a certain cost associated with it, say 10000 EUR/USD with iteration and 1 EUR/USD without iteration. The first can be prohibitively expensive, while the second is something you try even without solid proof that the decryption will yield something useful.

The numbers above are mostly made up, but show the idea. Of course the best thing is to have a high-entropy passphrase.

Would a 100 sec iteration time be even better? Yes and no. Cryptographically it would be a lot better, namely 100 times better. However, usability is a very important factor for security technology and one that gets overlooked surprisingly often. For LUKS, if you have to wait 2 minutes to unlock the LUKS container, most people will not bother and use less secure storage instead. It is better to have less protection against low-entropy passphrases and people actually use LUKS, than having them do without encryption altogether.

Now, what about decreasing the iteration time? This is generally a very bad idea, unless you know and can enforce that the users only use high-entropy passphrases. If you decrease the iteration time without ensuring that, then you put your users at increased risk, and considering how rarely LUKS containers are unlocked in a typical work-flow, you do so without a good reason. Don't do it. The iteration time is already low enough that users with low entropy passphrases are vulnerable. Lowering it even further increases this danger significantly.

LUKS2: Pretty much the same reasoning applies. The advantages of using GPUs or FPGAs in an attack have been significantly reduced, but that is the only main difference.

## 5.11 Some people say PBKDF2 is insecure?

There is some discussion that a hash-function should have a "large memory" property, i.e. that it should require a lot of memory to be computed. This serves to prevent attacks using special programmable circuits, like FPGAs, and attacks using graphics cards. PBKDF2 does not need a lot of memory and is vulnerable to these attacks. However, the publication usually referred in these discussions is not very convincing in proving that the presented hash really is "large memory" (that may change, email the FAQ maintainer when it does) and it is of limited usefulness anyways. Attackers that use clusters of normal PCs will not be affected at all by a "large memory" property. For example the US Secret Service is known to use the off-hour time of all the office PCs of the Treasury for password breaking. The Treasury has about 110'000 employees. Assuming every one has an office PC, that is significant computing power, all of it with plenty of memory for computing "large memory" hashes. Bot-net operators also have all the memory they want. The only protection against a resourceful attacker is a high-entropy passphrase, see items 5.9 and 5.10.

That said, LUKS2 defaults to Argon2, which has a large-memory property and massively reduces the advantages of GPUs and FPGAs.

## 5.12 What about iteration count with plain dm-crypt?

Simple: There is none. There is also no salting. If you use plain dm-crypt, the only way to be secure is to use a high entropy passphrase. If in doubt, use LUKS instead.

## 5.13 Is LUKS with default parameters less secure on a slow CPU?

Unfortunately, yes. However the only aspect affected is the protection for low-entropy passphrase or volume-key. All other security aspects are independent of CPU speed.

The volume key is less critical, as you really have to work at it to give it low entropy. One possibility to mess this up is to supply the volume key yourself. If that key is low-entropy, then you get what you deserve. The other known possibility to create a LUKS container with a bad volume key is to use /dev/urandom for key generation in an entropy-starved situation (e.g. automatic installation on an embedded device without network and other entropy sources or installation in a VM under certain circumstances).

For the passphrase, don't use a low-entropy passphrase. If your passphrase is good, then a slow CPU will not matter. If you insist on a low-entropy passphrase on a slow CPU, use something like "--iter-time=10000" or higher and wait a long time on each LUKS unlock and pray that the attacker does not find out in which way exactly your passphrase is low entropy. This also applies to low-entropy passphrases on fast CPUs. Technology can do only so much to compensate for problems in front of the keyboard.

Also note that power-saving modes will make your CPU slower. This will reduce iteration count on LUKS container creation. It will keep unlock times at the expected values though at this CPU speed.

## 5.14 Why was the default aes-cbc-plain replaced with aes-cbc-essiv?

Note: This item applies both to plain dm-crypt and to LUKS

The problem is that cbc-plain has a fingerprint vulnerability, where a specially crafted file placed into the crypto-container can be recognized from the outside. The issue here is that for cbc-plain the initialization vector (IV) is the sector number. The IV gets XORed to the first data chunk of the sector to be encrypted. If you make sure that the first data block to be stored in a sector contains the sector number as well, the first data block to be encrypted is all zeros and always encrypted to the same ciphertext. This also works if the first data chunk just has a constant XOR with the sector number. By having several shifted patterns you can take care of the case of a non-power-of-two start sector number of the file.

This mechanism allows you to create a pattern of sectors that have the same first ciphertext block and signal one bit per sector to the outside, allowing you to e.g. mark media files that way for recognition without decryption. For large files this is a practical attack. For small ones, you do not have enough blocks to signal and take care of different file starting offsets.

In order to prevent this attack, the default was changed to cbc-essiv. ESSIV uses a keyed hash of the sector number, with the encryption key as key. This makes the IV unpredictable without knowing the encryption key and the watermarking attack fails.

## 5.15 Are there any problems with "plain" IV? What is "plain64"?

First, "plain" and "plain64" are both not secure to use with CBC, see previous FAQ item.

However there are modes, like XTS, that are secure with "plain" IV. The next limit is that "plain" is 64 bit, with the upper 32 bit set to zero. This means that on volumes larger than 2TiB, the IV repeats, creating a vulnerability that potentially leaks some data. To avoid this, use "plain64", which uses the full sector number up to 64 bit. Note that "plain64" requires a kernel 2.6.33 or more recent. Also note that "plain64" is backwards compatible for volume sizes of maximum size 2TiB, but not for those > 2TiB. Finally, "plain64" does not cause any performance penalty compared to "plain".

## 5.16 What about XTS mode?

XTS mode is potentially even more secure than cbc-essiv (but only if cbc-essiv is insecure in your scenario). It is a NIST standard and used, e.g. in Truecrypt. From version 1.6.0 of cryptsetup onwards, aes-xts-plain64 is the default for LUKS. If you want to use it with a cryptsetup before version 1.6.0 or with plain dm-crypt, you have to specify it manually as "aes-xts-plain", i.e.

```
cryptsetup -c aes-xts-plain luksFormat <device>
```

For volumes >2TiB and kernels >= 2.6.33 use "plain64" (see FAQ item on "plain" and "plain64"):

```
cryptsetup -c aes-xts-plain64 luksFormat <device>
```

There is a potential security issue with XTS mode and large blocks. LUKS and dm-crypt always use 512B blocks and the issue does not apply.

## 5.17 Is LUKS FIPS-140-2 certified?

No. But that is more a problem of FIPS-140-2 than of LUKS. From a technical point-of-view, LUKS with the right parameters would be FIPS-140-2 compliant, but in order to make it certified, somebody has to pay real money for that. And then, whenever cryptsetup is changed or extended, the certification lapses and has to be obtained again.

From the aspect of actual security, LUKS with default parameters should be as good as most things that are FIPS-140-2 certified, although you may want to make sure to use /dev/random (by specifying --use-random on luksFormat) as randomness source for the volume key to avoid being potentially insecure in an entropy-starved situation.

## 5.18 What about Plausible Deniability?

First let me attempt a definition for the case of encrypted filesystems: Plausible deniability is when you store data inside an encrypted container and it is not possible to prove it is there without having a special passphrase. And at the same time it must be "plausible" that there actually is no hidden data there.

As a simple entropy-analysis will show that here may be data there, the second part is what makes it tricky.

There seem to be a lot of misunderstandings about this idea, so let me make it clear that this refers to the situation where the attackers can prove that there is data that either may be random or may be part of a plausible-deniability scheme, they just cannot prove which one it is. Hence a plausible-deniability scheme must hold up when the attackers know there is something potentially fishy. If you just hide data and rely on it not being found, that is just simple deniability, not "plausible" deniability and I am not talking about that in the following. Simple deniability against a low-competence attacker may be as simple as renaming a file or putting data into an unused part of a disk. Simple deniability against a high-skill attacker with time to invest is usually pointless unless you go for advanced steganographic techniques, which have their own drawbacks, such as low data capacity.

Now, the idea of plausible deniability is compelling and on a first glance it seems possible to do it. And from a cryptographic point of view, it actually is possible.

So, does the idea work in practice? No, unfortunately. The reasoning used by its proponents is fundamentally flawed in several ways and the cryptographic properties fail fatally when colliding with the real world.

First, why should "I do not have a hidden partition" be any more plausible than "I forgot my crypto key" or "I wiped that partition with random data, nothing in there"? I do not see any reason.

Second, there are two types of situations: Either they cannot force you to give them the key (then you simply do not) or they can. In the second case, they can always do bad things to you, because they cannot prove that you have the key in the first place! This means they do not have to prove you have the key, or that this random looking data on your disk is actually encrypted data. So the situation will allow them to waterboard/lock-up/deport you anyways, regardless of how "plausible" your deniability is. Do not have a hidden partition you could show to them, but there are indications you may? Too bad for you. Unfortunately "plausible deniability" also means you cannot prove there is no hidden data.

Third, hidden partitions are not that hidden. There are basically just two possibilities: a) Make a large crypto container, but put a smaller filesystem in there and put the hidden partition into the free space. Unfortunately this is glaringly obvious and can be detected in an automated fashion. This means that the initial suspicion to put you under duress in order to make you reveal your hidden data is given. b) Make a filesystem that spans the whole encrypted partition, and put the hidden partition into space not currently used by that filesystem. Unfortunately that is also glaringly obvious, as you then cannot write to the filesystem without a high risk of destroying data in the hidden container. Have not written anything to the encrypted filesystem in a while? Too bad, they have the suspicion they need to do unpleasant things to you.

To be fair, if you prepare option b) carefully and directly before going into danger, it may work. But then, the mere presence of encrypted data may already be enough to get you into trouble in those places were they can demand encryption keys.

Here is an additional reference for some problems with plausible deniability: <https://www.schneier.com/academic/paperfiles/paper-truecrypt-dfs.pdf> I strongly suggest you read it.

So, no, I will not provide any instructions on how to do it with plain dm-crypt or LUKS. If you insist on shooting yourself in the foot, you can figure out how to do it yourself.

## 5.19 What about SSDs, Flash, Hybrid and SMR Drives?

The problem is that you cannot reliably erase parts of these devices, mainly due to wear-leveling and possibly defect management and delayed writes to the main data area.

For example for SSDs, when overwriting a sector, what the device does is to move an internal sector (may be 128kB or even larger) to some pool of discarded, not-yet erased unused sectors, take a fresh empty sector from the empty-sector pool and copy the old sector over with the changes to the small part you wrote. This is done in some fashion so that larger writes do not cause a lot of small internal updates.

The thing is that the mappings between outside-addressable sectors and inside sectors is arbitrary (and the vendors are not talking). Also the discarded sectors are not necessarily erased immediately. They may linger a long time.

For plain dm-crypt, the consequences are that older encrypted data may be lying around in some internal pools of the device. Thus may or may not be a problem and depends on the application. Remember the same can happen with a filesystem if consecutive writes to the same area of a file can go to different sectors.

However, for LUKS, the worst case is that key-slots and LUKS header may end up in these internal pools. This means that password management functionality is compromised (the old passwords may still be around, potentially for a very long time) and that fast erase by overwriting the header and key-slot area is insecure.

Also keep in mind that the discarded/used pool may be large. For example, a 240GB SSD has about 16GB of spare area in the chips that it is free to do with as it likes. You would need to make each individual key-slot larger than that to allow reliable overwriting. And that assumes the disk thinks all other space is in use. Reading the internal pools using forensic tools is not that hard, but may involve some soldering.

What to do?

If you trust the device vendor (you probably should not...) you can try an ATA "secure erase" command. That is not present in USB keys though and may or may not be secure for a hybrid drive.

If you can do without password management and are fine with doing physical destruction for permanently deleting data (always after one or several full overwrites!), you can use plain dm-crypt.

If you want or need all the original LUKS security features to work, you can use a detached LUKS header and put that on a conventional, magnetic disk. That leaves potentially old encrypted data in the pools on the main disk, but otherwise you get LUKS with the same security as on a traditional magnetic disk. Note however that storage vendors are prone to lying to their customers. For example, it recently came out that HDDs sold without any warning or mentioning in the data-sheets were actually using SMR and that will write data first to a faster area and only overwrite the original data area some time later when things are quiet.

If you are concerned about your laptop being stolen, you are likely fine using LUKS on an SSD or hybrid drive. An attacker would need to have access to an old passphrase (and the key-slot for this old passphrase would actually need to still be somewhere in the SSD) for your data to be at risk. So unless you pasted your old passphrase all over the Internet or the attacker has knowledge of it from some other source and does a targeted laptop theft to get at your data, you should be fine.

## 5.20 LUKS1 is broken! It uses SHA-1!

No, it is not. SHA-1 is (academically) broken for finding collisions, but not for using it in a key-derivation function. And that collision vulnerability is for non-iterated use only. And you need the hash-value in verbatim.

This basically means that if you already have a slot-key, and you have set the PBKDF2 iteration count to 1 (it is > 10'000 normally), you could (maybe) derive a different passphrase that gives you the same slot-key. But if you have the slot-key, you can already unlock the key-slot and get the volume key, breaking everything. So basically, this SHA-1 vulnerability allows you to open a LUKS1 container with high effort when you already have it open.

The real problem here is people that do not understand crypto and claim things are broken just because some mechanism is used that has been broken for a specific different use. The way the mechanism is used matters very much. A hash that is broken for one use can be completely secure for other uses and here it is.

Since version 1.7.0, cryptsetup uses SHA-256 as default to ensure that it will be compatible in the future. There are already some systems where SHA-1 is completely phased out or disabled by a security policy.

## 5.21 Why is there no "Nuke-Option"?

A "Nuke-Option" or "Kill-switch" is a password that when entered upon unlocking instead wipes the header and all passwords. So when somebody forces you to enter your password, you can destroy the data instead.

While this sounds attractive at first glance, it does not make sense once a real security analysis is done. One problem is that you have to have some kind of HSM (Hardware Security Module) in order to implement it securely. In the movies, a HSM starts to smoke and melt once the Nuke-Option has been activated. In actual reality, it just wipes some battery-backed RAM cells. A proper HSM costs something like 20'000...100'000 EUR/USD and there a Nuke-Option may make some sense. BTW, a chipcard or a TPM is not a HSM, although some vendors are promoting that myth.

Now, a proper HSMs will have a wipe option but not a Nuke-Option, i.e. you can explicitly wipe the HSM, but by a different process than unlocking it takes. Why is that? Simple: If somebody can force you to reveal passwords, then they can also do bad things to you if you do not or if you enter a nuke password instead. Think locking you up for a few years for "destroying evidence" or for far longer and without trial for being a "terrorist suspect". No HSM maker will want to expose its customers to that risk.

Now think of the typical LUKS application scenario, i.e. disk encryption. Usually the ones forcing you to hand over your password will have access to the disk as well, and, if they have any real suspicion, they will mirror your disk before entering anything supplied by you. This neatly negates any Nuke-Option. If they have no suspicion (just harassing people that cross some border for example), the Nuke-Option would work, but see above about likely negative consequences and remember that a Nuke-Option may not work reliably on SSD and hybrid drives anyways.

Hence my advice is to never take data that you do not want to reveal into any such situation in the first place. There is no need to transfer data on physical carriers today. The Internet makes it quite possible to transfer data between arbitrary places and modern encryption makes it secure. If you do it right, nobody will even be able to identify source or destination. (How to do that is out of scope of this document. It does require advanced skills in this age of pervasive surveillance.)

Hence, LUKS has no kill option because it would do much more harm than good.

## 5.22 Does cryptsetup open network connections to websites, etc. ?

This question seems not to make much sense at first glance, but here is an example form the real world: The TrueCrypt GUI has a "Donation" button. Press it, and a web-connection to the TrueCrypt website is opened via the default browser, telling everybody that listens that you use TrueCrypt. In the worst case, things like this can get people tortured or killed.

So: Cryptsetup will never open any network connections except the local netlink socket it needs to talk to the kernel crypto API.

In addition, the installation package should contain all documentation, including this FAQ, so that you do not have to go to a web-site to read it. (If your distro cuts the docu, please complain to them.) In security software, any connection initiated to anywhere outside your machine should always be the result of an explicit request for such a connection by the user and cryptsetup will stay true to that principle.

## 5.23 What is cryptsetup CVE-2021-4122?

CVE-2021-4122 describes a possible attack against data confidentiality through LUKS2 online reencryption extension crash recovery.

An attacker can modify on-disk metadata to simulate decryption in progress with crashed (unfinished) reencryption step and persistently decrypt part of the LUKS device.

This attack requires repeated physical access to the LUKS device but no knowledge of user passphrases.

The decryption step is performed after a valid user activates the device with a correct passphrase and modified metadata. There are no visible warnings for the user that such recovery happened (except using the luksDump command). The attack can also be reversed afterward (simulating crashed encryption from a plaintext) with possible modification of revealed plaintext.

The problem was fixed in cryptsetup version 2.4.3 and 2.3.7.

For more info, please see the report here: <https://seclists.org/oss-sec/2022/q1/34>
