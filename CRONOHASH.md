# CronoHash — the specification moved (this copy was withdrawn)

**Português:** [CRONOHASH.pt-BR.md](CRONOHASH.pt-BR.md)

The normative specification is, and always was, in the main repository:
**[`HASH_TIME_BINDING.md` in ScorpionCodeBr/forensic-email](https://github.com/ScorpionCodeBr/forensic-email/blob/main/HASH_TIME_BINDING.md)**
(§8 for the issuance form), with `ARCHITECTURE.md` and the reference implementation
beside it. In case of any divergence, that repository governs. For a current summary,
see [README.md](README.md).

## Why the copy that lived here was withdrawn

This file used to hold a copy of the spec taken at Round 5 (2026-12-09) and left
frozen while the main repository kept moving. An external audit found it contradicting
the current specification in seven rules. Rather than re-synchronize a second copy —
which would rot again the same way — the copy was removed, so that nobody copies stale
rules into an implementation. The old text remains in this repository's git history,
for traceability; it is history, not specification.

The seven contradictions, briefly:

1. **"Trustless"** in the title and §8.4. The current spec rejects the word on purpose:
   the design is trust-minimized, and the remaining assumptions are named.
2. **Gap from zero**: `0 ≤ h_A − h_F ≤ G_max`. Current: `1 ≤ h_A − h_F ≤ G_max` — a
   same-block anchor cannot be issued honestly.
3. **Window of "minutes to about an hour."** Current reference: about one to two hours,
   because `F` is median-time-past, which lags real time by roughly an hour.
4. **A generic anchor time `A`.** Current: `A = MTP(h_A + K_A)`, reference `K_A` = 6,
   plus a published width cap `W_max = 10800 + 600·gap` seconds.
5. **"The salt stops dictionary attacks,"** unqualified. Refuted for a salt-holder
   (adversarial review C3, measured): the salt is not secret, and short, predictable
   content is recoverable by whoever holds it.
6. **"§8 not yet implemented," with an old test count.** §8 has since been implemented
   and tested in the main repository — in a regtest laboratory and on frozen real
   headers, never anchored live. Counts belong there, not in a copy.
7. **The old one-sided rule** ("false iff `S > A`"). Current: `S ≤ A` means only *not
   contradicted*, and `S > A` against a raw miner-chosen stamp can false-reject an
   honest claim.

If you arrived here from a link to the old spec: follow the normative link above, and
please update the link.
