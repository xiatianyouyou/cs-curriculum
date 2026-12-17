# Lecture 9 — Security and Cryptography, exercises

Driver: `../run_lecture09.py` (all asserted, log in `run-log.txt`).
Throwaway keys/passphrases lived only in a temp dir and were deleted;
no private key material is in this repo.

## Ex 1 Entropy
- 1a. 4 words from a 100,000-word dictionary: 4 × log2(100,000) ≈ **66.44 bits**.
- 1b. 8 alphanumeric chars (62 options each): 8 × log2(62) ≈ **47.63 bits**.
- 1c. The 4-word passphrase is stronger by ~18.8 bits ≈ 440,000× the space.
  Length from a large alphabet-per-symbol (words) beats symbol variety.
- 1d. At 10,000 guesses/s, average = half the space:
  words ≈ 1.58×10^8 years; alphanumeric ≈ 126,354 days ≈ 346 years.
  (Both resist *this* attacker; a fast offline hash on GPUs is a different
  threat model — that is what slow KDFs below are for.)

## Ex 2 Hash cross-check
Full netinst ISO (~700 MB) does not fit this VM's /tmp (512 MB), so the same
exercise on a smaller Debian artifact: downloaded the installer kernel
(12,171,200 bytes) from the Argentine mirror `debian.xfree.com.ar` and
checked its sha256 `14159c60…e4b6bed` against the official
`deb.debian.org` SHA256SUMS — **match**. The point stands: trust the hash
from the official site, not the mirror that served the bytes.

## Ex 3 Symmetric crypto
`openssl enc -aes-256-cbc -salt -pbkdf2`: ciphertext starts with the
`Salted__` magic + 8-byte salt, decrypts back byte-identical (`cmp` clean),
wrong passphrase fails. Note: CBC gives confidentiality, not authenticity —
nothing here detects tampering; modern tools prefer authenticated modes
(e.g. AES-GCM) or age/libsodium. Lecture's warning applies: don't roll
your own crypto.

## Ex 4 Asymmetric crypto
- 4a. SSH: generated a throwaway ed25519 keypair with a passphrase; wrong
  passphrase is rejected by `ssh-keygen -y` (private key really is encrypted
  at rest), correct one recovers the public key. Signed a random challenge
  (`ssh-keygen -Y sign`, key unlocked via ssh-agent) and verified with
  `allowed_signers`; tampered challenge rejected. This is the same
  challenge-response SSH login uses. No server to install it on (no sshd,
  same limit as Lecture 5).
- 4b. GPG: throwaway key generated (ed25519 sign primary + cv25519 encrypt
  subkey — ed25519 alone cannot encrypt, first attempt failed with
  "Wrong key usage").
- 4c. **Not done as written**: sending Anish an encrypted email needs a real
  mailbox/identity. Substitute done for real: encrypted a file to my own
  public key (armored PGP message) and decrypted with the private key,
  round-trip byte-identical.
- 4d. `git commit -S` in a throwaway repo, verified with
  `git show --show-signature` ("Good signature"); signed tag `v9` verified
  with `git tag -v`.

## Extras from the lecture body
- Commitment scheme: published sha256(r), reveal verifies, flipped r fails.
- KDF + salt: PBKDF2-HMAC-SHA256 ×600k ≈ 242 ms per guess (deliberately
  slow); same password + different salt → different stored hash, so a leaked
  table doesn't reveal which users share a password and rainbow tables die.
