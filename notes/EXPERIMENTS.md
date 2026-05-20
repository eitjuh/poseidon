# Lab notebook

Use this file like a diary: what you ran, what you understood, what to try next.  
Background reading: [docs/OVERVIEW.md](../docs/OVERVIEW.md).

---

## Template (copy per session)

**Date:**

**What I ran:** (e.g. `pnpm exp:trace`)

**What I learned:** (plain English, not jargon)

**Questions I still have:**

**Next step:**

---

## Example entry

**Date:** 2026-05-20

**What I ran:** `pnpm exp`

**What I learned:** Poseidon keeps 16 numbers in a “state” and repeats rounds of cubing + matrix multiply. Partial rounds only cube the first number — that’s cheaper in ZK proofs. Experiment 02 matching Plonky3 means the EF reference code agrees with a real library.

**Questions:** What would a “resultant attack” script actually build as equations?

**Next step:** Read grant problem “Attack with resultants” on the initiative page; skim ePrint 2024/886.

---

## Grant-aligned ideas (when you are ready)

See the table in [docs/OVERVIEW.md](../docs/OVERVIEW.md#how-this-connects-to-the-grant-you-mentioned). Pick one line and note progress here — that narrative matters more than re-running the demos.
