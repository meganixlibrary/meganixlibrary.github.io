---
title: "Security: Passwords"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Passwords"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Passwords

Passwords are key to a secure system. They secure your [user accounts](../Users_and_groups.md), [encrypted file systems](../Data-at-rest_encryption.md), and [SSH](../SSH_keys.md)/[GPG](../GnuPG.md) keys. They are the main way a computer chooses to trust the person using it, so a big part of security is just about picking secure passwords and protecting them.

## Choosing secure passwords

Passwords must be complex enough to not be easily guessed from e.g. personal information, or [cracked](https://en.wikipedia.org/wiki/Password_cracking) using methods like brute-force attacks. The tenets of strong passwords are based on *length* and *randomness*. In cryptography the quality of a password is often referred to as its [entropy](https://en.wikipedia.org/wiki/Password_strength#Entropy_as_a_measure_of_password_strength).

Insecure passwords include those containing or those using as a base before substitution/variation:

- Personally identifiable information (e.g., your dog's name, date of birth, area code, favorite video game)
- Simple character substitutions on words (e.g., `k1araj0hns0n`), as modern dictionary attacks can easily work with these
- Root "words" or common strings followed or preceded by added numbers, symbols, or characters (e.g., `DG091101%`)
- Common phrases or short strings of common dictionary words (e.g. `photocopyhauntbranchexpose`) including with character substitution (e.g. `Ph0toc0pyh4uN7br@nch3xp*se`) (See Diceware below for when a combination of dictionary words can be secure)
- Any of the [most common passwords](https://en.wikipedia.org/wiki/List_of_the_most_common_passwords)

The best choice for a password is something long (the longer, the better) and generated from a random source. It is important to use a long password. [Weak hash algorithms allow an 8-character password hash to be compromised in just a few hours.](https://www.theregister.com/2019/02/14/password_length)

Tools like [pwgen](https://archlinux.org/packages/?name=pwgen) or [apg](https://aur.archlinux.org/packages/apg/) (AUR) can generate random passwords. However, these passwords can be difficult to memorize. One memorization technique (for ones often typed) is to generate a long password and memorize a minimally secure number of characters, temporarily writing down the full generated string. Over time, increase the number of characters typed - until the password is ingrained in muscle memory and need not be remembered. This technique is more difficult, but can provide confidence that a password will not turn up in wordlists or "intelligent" brute force attacks that combine words and substitute characters.

Apart from password management, [keepassxc](https://archlinux.org/packages/?name=keepassxc) offers password/passphrase generation. It is possible to customize the generation in a GUI. Dictionary based passphrases are also supported.

One technique for memorizing a password is to use a mnemonic phrase, where each word in the phrase reminds you of the next character in the password. Take for instance “the girl is walking down the rainy street” could be translated to `t6!WdtR5` or, less simply, `t&6!RrlW@dtR,57`. This approach could make it easier to remember a password, but note that the various letters have very different probabilities of being found at the start of words ([Wikipedia:Letter frequency](https://en.wikipedia.org/wiki/Letter_frequency#Relative_frequencies_of_the_first_letters_of_a_word_in_the_English_language)).

Another effective technique can be to write randomly generated passwords down and store them in a *safe* place, such as in a wallet, purse, or document safe. Most people do a generally good job of protecting their physical valuables from attack, and it is easier for most people to understand physical security best practices compared to digital security practices.

It is also very effective to combine the mnemonic and random technique by saving long randomly generated passwords with a [password manager](../List_of_applications/Security.md#password-managers), which will be in turn accessed with a memorable "master password"/primary password that must be used only for that purpose. The master password must be memorized and never saved. This requires the password manager to be installed on a system to easily access the password (which could be seen as an inconvenience or a security feature, depending on the situation). Some password managers also have smartphone apps which can be used to display passwords for manual entry on systems without that password manager installed (if that is a common use case, you could still use easily typeable but secure passwords for each service instead of completely random ones, see below). Note that a password manager introduces a single point of failure if you ever forget the master password. Some password managers compute the contained passwords based on the master password and the service name where you want to log in instead of encrypting them, making it possible to use it on a new system without syncing any data.

It can be effective to use a memorable long series of unrelated words as a password. The theory is that if a sufficiently long phrase is used, the gained entropy from the password's length can counter the lost entropy from the use of dictionary words. This [xkcd comic](https://xkcd.com/936/) demonstrates the entropy tradeoff of this method, taking into account the limited set of possible words for each word in the passphrase. If the set of words you choose from is large (multiple thousand words) and you choose 5-7 or even more random words from it, this method provides great entropy, even assuming the attacker knows the set of possible words chosen from and the number of words chosen. The number of possible passphrases after settling on a set of words and number of words is: (number of words in the set of words to select from) to the power of (the number of words chosen for the passphrase). See e.g. [Diceware](https://www.rempe.us/diceware/) for more.

See [The passphrase FAQ](https://www.iusmentis.com/security/passphrasefaq/) or [Wikipedia:Password strength](https://en.wikipedia.org/wiki/Password_strength) for some additional background.

## Maintaining passwords

Once you pick a strong password, be sure to keep it safe. Watch out for [keyloggers](https://en.wikipedia.org/wiki/Keylogger) (software and hardware), screen loggers, [social engineering](https://en.wikipedia.org/wiki/Social_engineering_%28security%29), [shoulder surfing](https://en.wikipedia.org/wiki/Shoulder_surfing_%28computer_security%29), and avoid reusing passwords so insecure servers cannot leak more information than necessary. [Password managers](../List_of_applications/Security.md#password-managers) can help manage large numbers of complex passwords: if you are copy-pasting the stored passwords from the manager to the applications that need them, make sure to clear the copy buffer every time, and ensure they are not saved in any kind of log (e.g. do not paste them in plain terminal commands, which would store them in files like `.bash_history`). Note that password managers that are implemented as browser extensions may be vulnerable to [side channel attacks](https://www.spookjs.com). These can be mitigated by using password managers that run as separate applications.

As a rule, do not pick insecure passwords just because secure ones are harder to remember. Passwords are a balancing act. It is better to have an encrypted database of secure passwords, guarded behind a key and one strong master password, than it is to have many similar weak passwords. Writing passwords down is perhaps equally effective [\[1\]](https://www.schneier.com/blog/archives/2005/06/write_down_your.html), avoiding potential vulnerabilities in software solutions while requiring physical security.

Another aspect of the strength of the passphrase is that it must not be easily recoverable from other places.

If you use the same passphrase for disk encryption as you use for your login password (useful e.g. to auto-mount the encrypted partition or folder on login), make sure that `/etc/shadow` ends up on an encrypted partition or/and uses a strong key derivation function (i.e. yescrypt/argon2 or sha512 with PBKDF2, but not md5 or low iterations in PBKDF2) for the stored password hash (see [SHA password hashes](../SHA_hashes.md#sha-password-hashes) for more information).

> **Tip:** In 2023 Arch Linux switched the [default hashing](https://archlinux.org/news/changes-to-default-password-hashing-algorithm-and-umask-settings/) algorithm to yescrypt. If you have not customized the default, executing a password change with `passwd` is necessary (and sufficient) to apply the new default.

If you are backing up your password database, make sure that each copy is not stored behind any other passphrase which in turn is stored in it, e.g. an encrypted drive or an authenticated remote storage service, or you will not be able to access it in case of need; a useful trick is to protect the drives or accounts where the database is backed up using a simple cryptographic hash of the master password. Maintain a list of all the backup locations: if one day you fear that the master passphrase has been compromised you will have to change it immediately on all the database backups and the locations protected with keys derived from the master password.

Version-controlling the database in a secure way can be very complicated: if you choose to do it, you must have a way to update the master password of all the database versions. It may not always be immediately clear when the master password is leaked: to reduce the risk of somebody else discovering your password before you realize that it leaked, you may choose to change it on a periodical basis. If you fear that you have lost control over a copy of the database, you will need to change all the passwords contained in it within the time that it may take to brute-force the master password, according to its entropy.

## Password hashes

A hash is a one-way function, i.e. it is designed to make it impossible to deduct the input without computing the hash function with it (example: MD5, SHA).

A password-hash function is designed to make deducting a user-input (password) impossible without computing the hash function with it (example: bcrypt). A [key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) (KDF; examples: yescrypt, scrypt, PBKDF2) is a cryptographic algorithm designed to derive secret keys (e.g. an AES key, a password hash) from an input (a master key, a password). Hence, a KDF can serve multiple applications, including those of a password-hash function.

By default, Arch stores the hashed user passwords in the root-only-readable `/etc/shadow` file, separated from the other user parameters stored in the world-readable `/etc/passwd` file, see [Users and groups#User database](../Users_and_groups.md#user-database). See also [#Restricting root](restricting-root.md).

Passwords are set with the **passwd** command, which [stretches](https://en.wikipedia.org/wiki/Key_stretching) them with the system's crypt function and then saves them in `/etc/shadow`. The passwords are also [salted](https://en.wikipedia.org/wiki/Salt_%28cryptography%29) in order to defend them against [rainbow table](https://en.wikipedia.org/wiki/Rainbow_table) attacks. See also [How are passwords stored in Linux (Understanding hashing with shadow utils)](https://www.slashroot.in/how-are-passwords-stored-linux-understanding-hashing-shadow-utils).

Since password hashes follow a defined format, the method and parameter can be configured for subsequent new invocations of the *passwd* command. Hence, the individual hashes stored in the `/etc/shadow` file can be a heterogeneous mix of the hash functions supported by the system.

See [crypt(5)](https://man.archlinux.org/man/crypt.5) for more information on the format, hashing methods and parameters.

The `/etc/login.defs` file configures the [default password hashing](https://archlinux.org/news/changes-to-default-password-hashing-algorithm-and-umask-settings/) method `ENCRYPT_METHOD YESCRYPT` and its parameter `YESCRYPT_COST_FACTOR`.

For example, an increment of the default `YESCRYPT_COST_FACTOR` parameter will lead to a logarithmic increase of the compute time required to deduce the hash from a password. This applies, likewise, to a third-party trying to obtain the password secret, and the system to authenticate a user log-in.

In contrast, the compute time for the SHA-512 hash function is configured by a parameter with a linear influence. See [SHA password hashes](../SHA_hashes.md#sha-password-hashes) for information on the previous Arch default. Note the yescrypt algorithm internally uses SHA-256, HMAC and PBKDF2 to compute its password-hash. The main reason is to combine positive attributes of these widely used and tested functions for an enhanced resistance to attacks. For example, the usability of SHA for various purposes has resulted in hardware support for the function, i.e. the performance to compute a pure SHA hash has accelerated considerably, making its application as a password-hash function more and more derelict.

## Disallow empty passwords

Allowing empty passwords for authentication can increase the attack surface, e.g. see [CVE-2020-27780](https://nvd.nist.gov/vuln/detail/CVE-2020-27780), or [dirtyfrag (CVE-2026-43284 , CVE-2026-43500)](https://github.com/V4bel/dirtyfrag) - a manipulated `/etc/shadow` with a present `nullok` option from `pam_unix`.

To disallow empty passwords remove the `nullok` option in `/etc/pam.d/system-auth`:

`/etc/pam.d/system-auth`
```
auth       [success=1 default=bad]     pam_unix.so          try_first_pass
```

To list users with currently empty passwords:

```
# getent shadow | awk -F: '($2=="") {print $1}'
```

If the output lists users without an account on the local system (e.g. authenticating via [OpenLDAP](../OpenLDAP.md)), these remain unaffected by the `nullok` option removal.

## Enforcing strong passwords with pam_pwquality

PAM stands for the Pluggable Authentication Modules. *pam_pwquality* provides protection against [Dictionary attacks](https://en.wikipedia.org/wiki/Dictionary_attack) and helps configure a password policy that can be enforced throughout the system. It is based on *pam_cracklib*, so it is backwards compatible with its options.

[Install](../Help/Reading.md#installation-of-packages) the [libpwquality](https://archlinux.org/packages/?name=libpwquality) package.

> **Warning:** The *root* account is not affected by this policy by default.

> **Note:**
> - You can use the *root* account to set a password for a user that bypasses the desired/configured policy. This is useful when setting temporary passwords.
> - Current security guidelines around passwords, e.g. from NIST, but also from others, do not recommend enforcing special characters, since they often only lead to predictable alterations.

If for example you want to enforce this policy:

- prompt 2 times for password in case of an error (retry option)
- 10 characters minimum length (minlen option)
- at least 6 characters should be different from old password when entering a new one (difok option)
- at least 1 digit (dcredit option)
- at least 1 uppercase (ucredit option)
- at least 1 lowercase (lcredit option)
- at least 1 other character (ocredit option)
- cannot contain the words "myservice" and "mydomain"
- enforce the policy for root

Edit the `/etc/pam.d/passwd` file to read as:

```
#%PAM-1.0
password required pam_pwquality.so retry=2 minlen=10 difok=6 dcredit=-1 ucredit=-1 ocredit=-1 lcredit=-1 [badwords=myservice mydomain] enforce_for_root
password required pam_unix.so use_authtok yescrypt shadow
```

The `password required pam_unix.so use_authtok` instructs the *pam_unix* module to not prompt for a password but rather to use the one provided by *pam_pwquality*.

You can refer to the [pam_pwquality(8)](https://man.archlinux.org/man/pam_pwquality.8) and [pam_unix(8)](https://man.archlinux.org/man/pam_unix.8) man pages for more information.
