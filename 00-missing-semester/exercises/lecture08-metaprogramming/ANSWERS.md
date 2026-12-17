# Lecture 8 ex2 — Rust/Cargo version requirements, one use-case each

Cargo follows semantic versioning (major.minor.patch: breaking /
backwards-compatible feature / fix). Requirement syntaxes:

- **Caret `^1.2.3`** (= `>=1.2.3, <2.0.0`, Cargo's default): "I built
  against 1.2.3; take any compatible 1.x with fixes and features, but
  never a breaking 2.0." The normal choice for a library dependency.
  Note pre-1.0: `^0.2.3` means `<0.3.0`, `^0.0.3` means exactly 0.0.3 —
  before 1.0, minor bumps may break.
- **Tilde `~1.2.3`** (= `>=1.2.3, <1.3.0`): patch-level only. Use when
  a dependency's minor releases have bitten you, or you certified
  against 1.2.x and want security fixes without new features.
- **Wildcard `1.*` / `1.2.*` / `*`**: any matching version. Sensible
  for a leaf tool you rebuild and retest constantly, or `1.*` when you
  trust semver fully and want the newest 1.x always. `*` alone is
  almost never right for anything you ship.
- **Comparison `>=1.2, <1.5`**: a hard window. Use when 1.5 dropped
  the platform you need, or a known-bad release forces an upper bound
  below the next major.
- **Multiple `>=1.2, <1.5 || >=2.0`** (comma = AND in Cargo; separate
  requirements combined): support two API generations at once, e.g. a
  plugin that works with both the 1.x and 2.x host.

Lock file (`Cargo.lock`) then pins the exact resolved versions so
builds are reproducible; vendoring copies the dependency source into
the repo for total control at the cost of manual updates.
