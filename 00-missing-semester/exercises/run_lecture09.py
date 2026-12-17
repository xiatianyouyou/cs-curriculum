#!/usr/bin/env python3
"""Lecture 9 (Security and Cryptography) exercises, all asserted for real.

Throwaway keys/passphrases live only in a temp dir and are deleted at the
end; nothing private is written into the repo. Run: python3 run_lecture09.py
"""
import hashlib, hmac, math, os, secrets, shutil, subprocess, tempfile, time
from pathlib import Path

HERE = Path(__file__).parent / "lecture09-security"
LOG = []
def say(s=""):
    print(s); LOG.append(s)
def run(cmd, cwd=None, env=None, check=True, inp=None):
    e = dict(os.environ); e.update(env or {})
    r = subprocess.run(cmd, cwd=cwd, env=e, input=inp,
                       capture_output=True, text=True)
    if check and r.returncode != 0:
        raise AssertionError(f"{cmd} -> {r.returncode}\n{r.stdout}\n{r.stderr}")
    return r

tmp = Path(tempfile.mkdtemp(prefix="lec09-"))
try:
    # ---- Ex 1: Entropy -------------------------------------------------
    words = 4 * math.log2(100_000)          # 4 words from 100k dictionary
    alnum = 8 * math.log2(62)               # 8 chars, a-zA-Z0-9
    say(f"Ex1a 4 dictionary words: 4*log2(100000) = {words:.2f} bits")
    say(f"Ex1b 8 alphanumeric chars: 8*log2(62) = {alnum:.2f} bits")
    assert abs(words - 66.44) < 0.01 and abs(alnum - 47.63) < 0.01
    assert words > alnum                    # Ex1c: word passphrase stronger
    # Ex1d: attacker 10k guesses/s, average = half the space
    yrs = 2**(words - 1) / 10_000 / 86400 / 365.25
    days = 2**(alnum - 1) / 10_000 / 86400
    say(f"Ex1d avg crack @10k/s: words {yrs:.3g} years, alnum {days:.0f} days "
        f"({days/365.25:.0f} years)")
    assert yrs > 1e8 and 300 < days / 365.25 < 400
    say("Ex1c: the 4-word passphrase is stronger (~19 more bits = ~440,000x)")

    # ---- Hash properties + commitment scheme (lecture applications) ----
    h = lambda b: hashlib.sha1(b).hexdigest()
    assert h(b"hello") == "aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d"
    assert h(b"Hello") == "f7ff9e8b7bb2e09b70935a5d785e0cc5d9d0abf0"
    say("sha1('hello')/sha1('Hello') match lecture; 1 bit in -> unrelated out")
    r = secrets.randbits(64)
    commitment = hashlib.sha256(str(r).encode()).hexdigest()
    assert hashlib.sha256(str(r).encode()).hexdigest() == commitment
    assert hashlib.sha256(str(r ^ 1).encode()).hexdigest() != commitment
    say(f"commitment sha256(r)={commitment[:16]}... reveal verifies, "
        "flipped r does not (coin toss cannot be re-rolled)")

    # ---- Ex 2: hash cross-check, mirror file vs official SHA256SUMS ----
    # Full netinst ISO (~700MB) does not fit /tmp (512M) and wastes bandwidth;
    # same exercise on the Debian installer kernel from the Argentine mirror,
    # hash taken from the official deb.debian.org SHA256SUMS. See ANSWERS.md.
    mirror = Path("/tmp/lec09/linux.mirror")
    official = {}
    for line in Path("/tmp/lec09/installer-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        official[name.removeprefix("./")] = digest
    got = hashlib.sha256(mirror.read_bytes()).hexdigest()
    want = official["netboot/debian-installer/amd64/linux"]
    say(f"Ex2 mirror file sha256={got}")
    say(f"Ex2 official SHA256SUMS  ={want}")
    assert got == want
    say(f"Ex2 MATCH ({mirror.stat().st_size} bytes from debian.xfree.com.ar, "
        "hash from deb.debian.org)")

    # ---- KDF + salt (lecture: storing credentials) ---------------------
    pw = b"correct horse battery staple"
    salt1, salt2 = os.urandom(16), os.urandom(16)
    t0 = time.time()
    k1 = hashlib.pbkdf2_hmac("sha256", pw, salt1, 600_000)
    dt = time.time() - t0
    k2 = hashlib.pbkdf2_hmac("sha256", pw, salt2, 600_000)
    assert k1 != k2                                   # same pw, diff salt
    assert hmac.compare_digest(
        k1, hashlib.pbkdf2_hmac("sha256", pw, salt1, 600_000))
    assert not hmac.compare_digest(
        k1, hashlib.pbkdf2_hmac("sha256", b"wrong", salt1, 600_000))
    say(f"KDF pbkdf2-sha256 x600k: {dt*1000:.0f} ms/guess (deliberately slow); "
        "same password + different salt -> different stored hash; verify ok")

    # ---- Ex 3: symmetric AES-256-CBC via OpenSSL -----------------------
    plain = tmp / "secret.txt"
    plain.write_text("Hello, Module 0 - lecture 9 symmetric crypto\n" * 4)
    enc, dec = tmp / "secret.enc", tmp / "secret.dec"
    run(["openssl", "enc", "-aes-256-cbc", "-salt", "-pbkdf2",
         "-in", str(plain), "-out", str(enc), "-pass", "pass:throwaway-9"])
    head = enc.read_bytes()[:8]
    assert head == b"Salted__", head
    assert plain.read_bytes() not in enc.read_bytes()
    run(["openssl", "enc", "-aes-256-cbc", "-d", "-pbkdf2",
         "-in", str(enc), "-out", str(dec), "-pass", "pass:throwaway-9"])
    assert run(["cmp", str(plain), str(dec)]).returncode == 0
    bad = run(["openssl", "enc", "-aes-256-cbc", "-d", "-pbkdf2",
               "-in", str(enc), "-out", str(tmp / "bad.dec"),
               "-pass", "pass:wrong"], check=False)
    assert bad.returncode != 0
    say(f"Ex3 AES-256-CBC: header {head!r}, ciphertext {enc.stat().st_size}B "
        f"vs plaintext {plain.stat().st_size}B, decrypt cmp identical, "
        "wrong passphrase fails")

    # ---- Ex 4a: SSH keypair, passphrase-protected, sign/verify ---------
    key = tmp / "id_ed25519"
    run(["ssh-keygen", "-t", "ed25519", "-f", str(key),
         "-N", "throwaway-pass-9", "-C", "lec09-throwaway"])
    assert (tmp / "id_ed25519.pub").exists()
    wrong = run(["ssh-keygen", "-y", "-P", "wrong", "-f", str(key)],
                check=False)
    assert wrong.returncode != 0                      # private key encrypted
    pub = run(["ssh-keygen", "-y", "-P", "throwaway-pass-9",
               "-f", str(key)]).stdout.split()[1]
    assert pub == (tmp / "id_ed25519.pub").read_text().split()[1]
    fp = run(["ssh-keygen", "-lf", str(tmp / "id_ed25519.pub")]).stdout.strip()
    challenge = tmp / "challenge.txt"
    challenge.write_text("server random challenge: " + secrets.token_hex(16))
    # sign needs the passphrase: feed via SSH_ASKPASS-free route, ssh-agent
    agent = run(["ssh-agent", "-s"]).stdout
    sock = [l for l in agent.splitlines() if "SSH_AUTH_SOCK" in l][0]
    sock = sock.split("=")[1].split(";")[0]
    pid = [l for l in agent.splitlines() if "SSH_AGENT_PID" in l][0]
    pid = pid.split("=")[1].split(";")[0]
    env = {"SSH_AUTH_SOCK": sock}
    ask = tmp / "askpass.sh"
    ask.write_text("#!/bin/sh\necho throwaway-pass-9\n"); ask.chmod(0o700)
    run(["ssh-add", str(key)], env={**env, "SSH_ASKPASS": str(ask),
                                     "SSH_ASKPASS_REQUIRE": "force",
                                     "DISPLAY": ":0"})
    run(["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", "file",
         str(challenge)], env=env)
    signers = tmp / "allowed_signers"
    signers.write_text("lec09 " + (tmp / "id_ed25519.pub").read_text())
    sig = str(challenge) + ".sig"
    ok = run(["ssh-keygen", "-Y", "verify", "-f", str(signers),
              "-I", "lec09", "-n", "file", "-s", sig],
             inp=challenge.read_text())
    assert "Good" in ok.stderr or "Good" in ok.stdout
    challenge.write_text(challenge.read_text() + "tampered")
    badv = run(["ssh-keygen", "-Y", "verify", "-f", str(signers),
                "-I", "lec09", "-n", "file", "-s", sig],
               inp=challenge.read_text(), check=False)
    assert badv.returncode != 0
    run(["kill", pid], check=False)
    say(f"Ex4a SSH ed25519 {fp.split()[1]}: private key passphrase-encrypted "
        "(wrong pass rejected), challenge signed via agent, verify Good, "
        "tampered challenge rejected")

    # ---- Ex 4b/4d: GPG key, encrypt/decrypt, signed commit + tag -------
    gnupg = tmp / "gnupg"; gnupg.mkdir(); gnupg.chmod(0o700)
    genv = {"GNUPGHOME": str(gnupg)}
    # ed25519 can sign but not encrypt: primary sign key + cv25519 encr subkey
    run(["gpg", "--batch", "--pinentry-mode", "loopback",
         "--passphrase", "throwaway-gpg-9", "--quick-generate-key",
         "Lec09 Throwaway <lec09@example.invalid>", "ed25519", "sign",
         "1d"], env=genv)
    keyid = run(["gpg", "--list-keys", "--with-colons"],
                env=genv).stdout
    fpr = [l.split(":")[9] for l in keyid.splitlines()
           if l.startswith("fpr")][0]
    run(["gpg", "--batch", "--pinentry-mode", "loopback",
         "--passphrase", "throwaway-gpg-9", "--quick-add-key",
         fpr, "cv25519", "encr", "1d"], env=genv)
    msg, msgenc, msgdec = tmp/"msg.txt", tmp/"msg.asc", tmp/"msg.dec"
    msg.write_text("encrypted to my own public key (Ex4c substitute)\n")
    run(["gpg", "--batch", "--yes", "--trust-model", "always",
         "-e", "-r", fpr, "--armor", "-o", str(msgenc), str(msg)], env=genv)
    assert "BEGIN PGP MESSAGE" in msgenc.read_text()
    run(["gpg", "--batch", "--pinentry-mode", "loopback",
         "--passphrase", "throwaway-gpg-9", "-d", "-o", str(msgdec),
         str(msgenc)], env=genv)
    assert msgdec.read_bytes() == msg.read_bytes()
    say(f"Ex4b GPG key {fpr[:16]}... generated; Ex4c substitute: encrypt to "
        "own public key + decrypt with private key round-trips "
        "(emailing Anish not done, see ANSWERS.md)")

    repo = tmp / "signed-repo"; repo.mkdir()
    genv2 = {**genv, "GIT_CONFIG_GLOBAL": str(tmp / "gitconfig"),
             "GIT_CONFIG_SYSTEM": "/dev/null"}
    run(["git", "init", "-q"], cwd=repo, env=genv2)
    for k, v in [("user.name", "Lec09 Throwaway"),
                 ("user.email", "lec09@example.invalid"),
                 ("user.signingkey", fpr), ("commit.gpgsign", "true"),
                 ("gpg.program", "gpg")]:
        run(["git", "config", k, v], cwd=repo, env=genv2)
    (repo / "a.txt").write_text("signed commit demo\n")
    run(["git", "add", "a.txt"], cwd=repo, env=genv2)
    # gpg needs passphrase without a tty: wrapper script
    wrap = tmp / "gpg-wrap.sh"
    wrap.write_text("#!/bin/sh\nexec gpg --batch --pinentry-mode loopback "
                    "--passphrase throwaway-gpg-9 \"$@\"\n")
    wrap.chmod(0o700)
    run(["git", "config", "gpg.program", str(wrap)], cwd=repo, env=genv2)
    run(["git", "commit", "-q", "-S", "-m", "lec09 signed commit"],
        cwd=repo, env=genv2)
    show = run(["git", "show", "--show-signature", "--stat"],
               cwd=repo, env=genv2)
    assert "Good signature" in show.stderr + show.stdout
    run(["git", "tag", "-s", "v9", "-m", "lec09 signed tag"],
        cwd=repo, env=genv2)
    tagv = run(["git", "tag", "-v", "v9"], cwd=repo, env=genv2)
    assert "Good signature" in tagv.stderr + tagv.stdout
    say("Ex4d git commit -S verified by git show --show-signature "
        "('Good signature'); signed tag v9 verified by git tag -v")

    say("\nALL LECTURE 9 ASSERTIONS PASSED")
finally:
    shutil.rmtree(tmp, ignore_errors=True)   # throwaway private keys deleted
    HERE.mkdir(parents=True, exist_ok=True)
    (HERE / "run-log.txt").write_text("\n".join(LOG) + "\n")
