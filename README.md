# time-hash-trustless

**Português:** [README.pt-BR.md](README.pt-BR.md) · **Spec:** [CRONOHASH.md](CRONOHASH.md) · **Spec PT-BR:** [CRONOHASH.pt-BR.md](CRONOHASH.pt-BR.md) · **Discussion:** [DISCUSSION.md](DISCUSSION.md)

## What this is

A standalone, discussion-first home for **CronoHash** — the trustless, bilateral hash-time binding:

> A hash bound to time on both sides. Freshness below, anchor above.

- **Hash:** `H = SHA-256(canonical || B_F || salt)`, where `B_F` is the latest public block hash at issuance. The signature covers `H`; the Merkle leaf is `SHA-256(H || sig)`.
- **Time:** the content is proved issued inside a narrow public window `S ∈ [F, A]`, where `F` is the freshness block time and `A` is the anchor time, with a published maximum gap `0 ≤ h_A − h_F ≤ G_max` (reference: 6 blocks, about 1 hour on Bitcoin).
- **Trustless:** no timestamp authority, no central clock, no provider timestamp. Freshness is read directly from chain headers. Anchoring is permissionless. Verification is offline. The anchorer is an untrusted convenience.

A window, not an exact second. That limit is stated in the spec, on purpose.

## What this is not

- **Not a new hash function.** The primitive is established: Haber & Stornetta (1991), RFC 3161 (2001), OpenTimestamps (2016). The contribution here is narrow: a freshness commitment plus a published maximum anchor gap, turning a one-sided "existed by `A`" proof into a two-sided issuance window `[F, A]`.
- **Not the BlythexPP/CronoHash project.** That is a different project, a quantum-secure hashing algorithm. This repo is about hash-time binding for communications and records. Same short name in search, different thing — see [DISCUSSION.md](DISCUSSION.md).
- **Not a time-lock puzzle.** A CronoHash does not delay opening. It binds a hash to a time.
- **Not a finished implementation.** The spec (§8 in [CRONOHASH.md](CRONOHASH.md)) is written. Its proof of concept is not: no freshness commitment, no maximum-gap check, no `[F, A]` verification yet.

## Why a separate repo

This spec lives inside [Forensic Email](https://github.com/ScorpionCodeBr/forensic-email) as its reusable layer (`HASH_TIME_BINDING.md`, §8). That is its first application: emails and certificates.

This repo exists so the time-binding itself can be discussed on its own, without the email legal baggage — for contracts, certificates, photographs, public records, bank snapshots, oracle data, or anything else that can be hashed.

## Status

- Spec: written, EN + PT-BR, in [CRONOHASH.md](CRONOHASH.md)
- PoC for §8: not yet implemented
- Open questions: see [DISCUSSION.md](DISCUSSION.md) — `G_max`, freshness source, second chain, reorg handling

Please discuss in Issues. No personal data in issues, please.
