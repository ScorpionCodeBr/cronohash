# CronoHash — Bilateral Hash-Time Binding

**Português:** [README.pt-BR.md](README.pt-BR.md) · **Discussion:** [DISCUSSION.md](DISCUSSION.md)

> **This repository is a discussion door, not a copy of the specification.**
> The single normative source is
> **[github.com/ScorpionCodeBr/forensic-email](https://github.com/ScorpionCodeBr/forensic-email)**,
> in particular
> [`HASH_TIME_BINDING.md` §8](https://github.com/ScorpionCodeBr/forensic-email/blob/main/HASH_TIME_BINDING.md),
> `ARCHITECTURE.md`, and the reference implementation under `proof-of-concept/`.
> If anything here ever diverges from that repository, **that repository governs**.
> A second copy of the spec lived here once and rotted into contradiction; see
> [CRONOHASH.md](CRONOHASH.md) for what was withdrawn and why. This page therefore
> avoids counts and status numbers that age badly: for the current test count, run
> `proof-of-concept/run_tests.py` there; for the current version, read `VERSION` there.

## What CronoHash is

A hash bound to time on both sides — freshness below, anchor above. In its basic
form it answers only *"did this exact content exist no later than this public
block?"* In its issuance form (§8 of the normative spec) it answers the stronger
question: *"was this signed, freshness-committed form assembled inside this narrow
public window `[F, A]`?"* The content itself may have existed earlier in some other
form. A window, never an instant.

It is the reusable time layer of Forensic Email, its first application, discussed
here on its own — for contracts, certificates, photographs, public records, or
anything else that can be hashed.

## The current rules, in brief

A summary for orientation only; the normative text governs.

- **Freshness.** Before signing, the issuer reads the latest block hash `B_F` at
  height `h_F` from a qualifying external public chain and hashes it in:
  `H = SHA-256(canonical || B_F || salt)`. `F` is the **median-time-past at `h_F`**
  (the median of the 11 blocks ending at `h_F`, inclusive) — never the raw,
  miner-chosen stamp alone.
- **Gap.** The anchor height must satisfy **`1 ≤ h_A − h_F ≤ G_max`** (reference
  `G_max` = 6 blocks, fixed before issuance; the verifier enforces the smaller of
  the bundle's value and the chain's published value it knows independently). The
  lower bound is 1, not 0: a same-block anchor would require the content to commit
  to the hash of a block containing its own anchor.
- **Upper bound.** `A` is confirmation-delayed: **`A = MTP(h_A + K_A)`**, reference
  `K_A` = 6 — not the anchor block's raw timestamp, which one low stamp could use
  to false-reject an honest issuer. A published width cap also applies:
  **`W_max = 10800 + 600·gap`** seconds.
- **Window.** In the reference configuration the window is **about one to two
  hours**, because median-time-past lags real time by roughly an hour; on a slower
  or burstier chain the same `G_max` spans more wall-clock time. The verifier
  reports the measured `[F, A]` and its width, never a single instant and never an
  assumed width.
- **Leaves.** Signed content anchors the **signature-bound leaf**
  `SHA-256(H || sig)`, so a key obtained later cannot sign an old anchored hash
  into the past. The unsigned Lite form has its own domain-separated leaf,
  `SHA-256("FE-LITE-1" || 0x00 || H)`, with freshness mandatory in the implemented
  form; it claims existence of the committed form only — no key possession, no
  signature time, no delivery — and cannot be traded up into a signed claim. Raw
  `H` is a leaf payload in no mode.
- **Salt, honestly.** A fresh 256-bit salt stops precomputation and dictionary
  attacks by an observer who does not hold it. It does **not** stop a salt-holder,
  who tests candidate contents at one SHA-256 each — the salt is not secret, it
  travels with the bundle (adversarial review C3, measured in the main repository).
  Short, predictable content must be treated as recoverable by a salt-holder, and
  the bundle as confidential.
- **One-sided claims are weak.** Without freshness there is no lower bound: `S ≤ A`
  means only *not contradicted*, and `S > A` against a raw miner-chosen stamp can
  false-reject an honest claim, since a block stamped low can contain a hash created
  after its stated time. Dated claims belong in the issuance form.
- **"Trustless" is rejected on purpose.** The design is trust-minimized: no
  timestamp authority, no central clock, no provider timestamp, permissionless
  anchoring, offline verification against the verifier's own headers. But real
  assumptions remain — the chain's durability and majority honesty, the correctness
  of the headers the verifier checks, the issuer's device and key, and the issuer
  actually following the protocol. Naming them is the point; "trustless" hides them.
- **Key possession is not identity.** A signature shows who held the key, not which
  person that was; a shared, leaked, or stolen key signs identically. Nothing here
  proves delivery, truth, or that a `From` header is honest.

## What this is not

- **Not a new hash function, and probably not a new combination.** Haber &
  Stornetta (1991), RFC 3161 (2001), OpenTimestamps (2016), and decades of signed,
  timestamped mail came first; no exhaustive prior-art search has been done. The
  narrow contribution claimed is a specified canonicalization with a frozen test
  vector, signature-bound leaves, a verifier that refuses bundle-supplied trust
  roots, a mapping onto the rules of evidence with its limits stated, and — for §8 —
  a freshness commitment plus a published maximum anchor gap turning a one-sided
  proof into a two-sided window. A protocol rule, not a primitive.
- **Not the BlythexPP/CronoHash project**, a different project (a quantum-secure
  hashing algorithm). Same short name in search, different thing.
- **Not a time-lock puzzle.** A CronoHash does not delay opening; it binds a hash
  to a time.

## Real state

Implemented and tested in the main repository — including FE4 (attachment names,
types, and the MIME tree bound) inside the two-sided §8 window in
`cronohash-bundle/2`, checked by the production verifier, and the Lite form above.
That path is exercised in a **regtest laboratory and on frozen real headers; no §8
anchor has ever been run live**. `cronohash-bundle/1` remains FE3, with attachment
names and types unbound. The server receipt and Full do exist in the production
verifier (`cronohash-bundle/3`), in that regtest laboratory only — a signed
attestation of whoever held the pinned key, never delivery observed or reading, and
no client receipt yet. The one live anchor observed is an **unsigned** OpenTimestamps
test leaf checked offline in a real Bitcoin block, one calendar of four: not a signed
anchor, not §8. There is a Portuguese-first local app and an unsigned Windows 11
installer, tested as a user under Wine in Windows 11 mode; real Windows 11 has not yet
been retested by the author, and that retest is the final proof. The download, its SHA-256 and the SmartScreen note live in the [main repository](https://github.com/ScorpionCodeBr/forensic-email#download-for-windows). Mail diversity has been
measured only on a synthetic corpus — which measures the shapes it was told about, not
a percentage of real-world mail — and **no adoption, no deployment, no anchor service, and
no independent review of the code** — the tests, and an internal adversarial audit that
closed six real holes, were written by the same project that wrote the code. A
chain the project mines itself proves the code path, not resistance to anyone else's
reorganization.

If you build mail clients, work on digital evidence, or do cryptography: take it,
attack it, improve it. Open questions are in [DISCUSSION.md](DISCUSSION.md). No
permission needed (MIT).
