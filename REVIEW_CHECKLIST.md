# Independent Review Checklist — CronoHash

This repository is the discussion doorway; the normative specification and reference code live in `ScorpionCodeBr/forensic-email`. Use this checklist when reviewing the claim *"freshness below, anchor above, a window not an instant"*:

- [ ] **Freshness bound (lower):** Verify what prevents an attacker from pre-dating a commitment before the freshness source existed.
- [ ] **Anchor bound (upper):** Verify how the commitment enters a public timechain Merkle tree and how confirmation depth bounds post-dating.
- [ ] **Window semantics:** Confirm no API, UI or report collapses the resulting `[lower, upper]` interval into a misleading single instant.
- [ ] **Key & signature scope:** Check whether author signatures cover canonical bytes (including salt and attachments) without ambiguity.
- [ ] **Offline verification:** Confirm a skeptical third party can verify the package without contacting the sender or trusting a central server.
- [ ] **Honest limits:** Confirm documentation explicitly notes what the protocol cannot prove (device compromise, human authorship vs. key possession, deep reorgs).
