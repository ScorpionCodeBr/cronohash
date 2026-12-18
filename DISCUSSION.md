# Discussion — open questions

This repository is a discussion door for CronoHash. The normative specification and
code live in [ScorpionCodeBr/forensic-email](https://github.com/ScorpionCodeBr/forensic-email)
(`HASH_TIME_BINDING.md` §8, `ARCHITECTURE.md`, `proof-of-concept/`); if anything here
diverges from there, that repository governs. Please open an Issue or a Discussion for
each question, in English or Portuguese — here for the time layer itself, there for
bugs in the specification or the code.

Nothing below is a promise or a roadmap. These are the honest limits of the project,
phrased as the questions they actually are. There is today no adoption, no deployment,
no anchor service, and no independent review of the code.

## 1. A receipt, and a Full mode, beyond the laboratory

Lite, Standard and Full now ship in the main repository: `cronohash-bundle/3` adds a
server receipt to the production verifier, pins enforced in both directions, capped
claimed time, non-delivery as its own attestation — in a regtest laboratory only, no
client receipt, no reason code in the signed object, and a passing test as the ceiling
(a pinned key signing "delivered" for mail nobody delivered passes every check).

- What should a signed receipt attestation bind, and whose clock, if anyone's, should
  a verifier ever read? A receipt is an attestation, never observed delivery — how
  should a verdict say that so a court cannot misread it?
- How late may a receipt be anchored before it stops meaning anything, and who sets
  that cap?

## 2. Anchoring §8 live

The two-sided window is exercised in a regtest laboratory and on frozen real headers.
No §8 anchor transaction has ever been broadcast by this project; the live anchor
observed so far is an unsigned OpenTimestamps test leaf checked offline in a real
Bitcoin block, one calendar of four, which is one-sided — not a signed anchor, not §8.

- What would a credible first live issuance look like — which chain, whose headers,
  what fee and congestion behavior when a bundle is about to miss `G_max`?
- A bundle that misses `G_max` may still verify as a basic, one-sided timestamp. Is
  that downgrade a feature, or an invitation to present the weaker claim as the
  stronger one?

## 3. Adoption, and who would run this

No provider runs this, no court has accepted a bundle, and verification today needs a
pinned author key, a checkpoint, and a header file supplied out of band.

- Is "read `B_F` from your own headers" realistic for a mail client or a notary, or
  does it need a specified light-client procedure before anyone can adopt it?
- Should anchor roots mix hashes from many organizations (better privacy) or stay
  per-organization (simpler accountability)?
- A second independent chain is recommended for high-value content. Which chains
  qualify, who decides, and must freshness and anchor be on the same chain?

## 4. Long-term validation and certificates

The code pins a bare public key from the verifier's own source. Certificate machinery,
embedded revocation status, and verification decades later are production design, not
code.

- If a key is reported compromised after a message was anchored, what should a verifier
  conclude? Anchored before the report does not show the key was uncompromised when it
  signed, since compromises are usually discovered late.
- What evidence must travel in the bundle at signing time so that a signature remains
  checkable after certificates expire, issuers disappear, and algorithms age?

## 5. Privacy of a bundle that carries the whole message

The current issuance bundle carries the raw message, and the salt travels with it. The
salt does not protect short, predictable content from whoever holds it (C3), so the
bundle is confidential in every mode.

- Can a verifier be given less — redacted parts, a covered subset, a proof about one
  attachment — without reopening the display attacks the canonicalization exists to
  reject?
- What does an anchorer or a calendar learn from timing and batch membership alone, and
  what is the honest mitigation, if any?

## 6. A second implementation, and independent review

One implementation, tested by its own authors, is a specification that has never met a
stranger. The frozen test vectors exist so that a second implementation can disagree
in public.

- Would you implement the canonicalization or the §8 verifier independently, in any
  language, and report where the spec is ambiguous? That is probably the single most
  useful contribution available.
- Where would an outside cryptographer start attacking: the median-time-past geometry,
  the width cap, the sustained low-stamp skew that no consensus rule bounds, or the
  parser?

## 7. Parameters that are decided, but not sacred

Reference values today: `G_max` = 6 blocks, `K_A` = 6 confirmations,
`W_max = 10800 + 600·gap` seconds, median-time-past at both ends. They were measured,
not revealed.

- Should `G_max` differ per chain, per application, or per tier — and what evidence
  would justify a different number, rather than a preference?
- The width cap constants are calibrated on one chain's block interval. What is the
  principled form for another?

## Answered, kept for the record

- **Name.** This repository was once named to avoid confusion with `BlythexPP/CronoHash`,
  a different project (a quantum-secure hashing algorithm). Answered 2026-12-09: renamed
  to `cronohash`, with the distinction stated in the README.
- **A proof of concept for §8, and median-time-past versus raw stamps.** Both settled in
  the main repository: §8 is implemented and tested there (regtest and frozen real
  headers, never live), and both ends of the window use median-time-past. See
  [CRONOHASH.md](CRONOHASH.md) for the rules the frozen copy here got wrong.

## Origin

CronoHash is the reusable time layer of Forensic Email, its first application. A copy of
the specification once lived here and rotted into contradiction, so this repository no
longer carries one: it carries a summary, these questions, and a pointer to the single
normative source.
