# Discussion — open questions

This repo is for discussion. Please open an Issue for each question, in English or Portuguese.

## 1. `G_max` — how narrow should the window be?

Reference in the spec: 6 blocks, about 1 hour on Bitcoin.

- Is 6 blocks the right default, or should it be smaller (2–3 blocks) for emails and certificates?
- Should `G_max` be per-chain, per-application, or per-tier?
- What happens in fee congestion: does a bundle that misses `G_max` downgrade to a basic timestamp, or is it rejected outright?

## 2. Freshness source — how does the issuer read `B_F` trustlessly?

The spec requires `B_F` to be read directly from chain headers, not from an anchorer or a server.

- Is "own node" a realistic requirement for an email client or a notary?
- Are light-client header checks enough, or do we need a specified header-verification procedure?
- Which chains qualify as freshness sources, and who decides?

## 3. Second chain

The spec recommends a second independent chain for high-value content.

- Litecoin is a candidate in Forensic Email Round 5. Is it the right second chain, or should it be another?
- Does the freshness block and the anchor block need to be on the same chain?

## 4. Reorgs and block-time slop

- How many confirmations before `[F, A]` is treated as final?
- Median-time-past vs block timestamp: which one should `F` and `A` use, and how is the slop reported to the verifier?

## 5. Name

- This repo is `time-hash-trustless` to avoid confusion with `BlythexPP/CronoHash`, a different project (a quantum-secure hashing algorithm). The layer itself is still called **CronoHash** inside the spec.
- Is `time-hash-trustless` the right repo name, or should the repo be named after the layer despite the collision?
- Update 2026-12-09: answered — repo renamed to `cronohash` (GitHub rename + English title/description), keeping the note above as the reason the old name was chosen.

## 6. Proof of concept for §8

- The PoC in Forensic Email covers the basic form only. What is the smallest PoC that demonstrates §8: freshness commitment, maximum-gap check, and `[F, A]` verification?
- Should the PoC live here, in Forensic Email, or in both?

## Origin

Spec copied from Forensic Email, `HASH_TIME_BINDING.md` §8 (commit `4d8a341`, Round 5, 2026-12-09), as `CRONOHASH.md` / `CRONOHASH.pt-BR.md`. Forensic Email remains the first application. Changes here should be proposed back there, and vice versa, until the two copies are reconciled or this repo becomes the canonical home for the spec.
