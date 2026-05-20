# What is all of this? (plain-language guide)

If you opened this repo and felt lost, start here. The README tells you *how to run* things; this page tells you *what they mean*.

---

## The one-sentence version

**Poseidon** is a hash function designed for **zero-knowledge (ZK) proofs**, not for normal apps like password storage. This repo is a **playground** where you run small scripts that exercise Poseidon the same way the **Ethereum Foundation** does when they study whether it is secure enough for Ethereum.

You are **not** building a new hash from scratch. You are learning and demonstrating that you can work with the real tools and parameters the EF publishes.

---

## Why does Ethereum care?

Many Ethereum features (rollups, privacy, proof systems) need to prove “I ran this computation correctly” without revealing all the data. That proof is often built from **arithmetic circuits** over a **prime field** (integers modulo a big prime `p`).

Normal hashes like SHA-256 are awkward inside those circuits: they use bit operations that are expensive to prove. **Poseidon** is built from field additions and multiplications so the proof stays small and fast. That is why Starknet, Plonky3, and the EF Poseidon Initiative focus on it.

**Poseidon2** is a newer variant with a tweaked design (often cheaper in circuits). This repo mostly uses **Poseidon1** parameters because that is what the **2026 EF bounties and grants** target (especially over the **KoalaBear** field).

---

## What is a “hash” here?

In everyday use, a hash maps data → short fingerprint. In this world:

| Idea | Meaning |
|------|---------|
| **State** | A vector of `t` numbers in `0 … p-1` (the “internal memory” of the permutation) |
| **Permutation** | A reversible function on the state: same size in and out, designed to mix data |
| **Sponge / compression mode** | Ways to turn the permutation into a hash: absorb input, squeeze output |
| **Round** | One layer of: add constants → S-box (nonlinear) → linear layer (MDS matrix) |

Poseidon repeats many **rounds** so small changes in input spread everywhere (diffusion). Cryptanalysts try to find **shortcuts** (collisions, preimages, structured solutions) with fewer rounds or less work than brute force.

---

## KoalaBear — what is that number?

**KoalaBear** is a name for this prime:

```text
p = 2^31 - 2^24 + 1 = 2,130,706,433
```

It is small enough for 32-bit-friendly ZK systems (e.g. Plonky3) but still large enough for cryptography. The EF **Poseidon-31** bounties and many 2026 challenges use:

- Field: KoalaBear  
- S-box: `x ↦ x³` (written **α = 3**)  
- State width: **t = 16** (16 field elements in the state)

You will see `KOALABEAR_P` in `lib/params.py` — that is just `p`.

---

## Parameters you will see everywhere

| Symbol | Name | Typical value here | Meaning |
|--------|------|-------------------|---------|
| **t** | width | 16 | State size (number of field elements) |
| **R_F** | full rounds | 6 or 8 | Rounds where **every** state word goes through the S-box |
| **R_P** | partial rounds | 0–20 | Rounds where **only the first** word gets the S-box (cheaper) |
| **α** | S-box exponent | 3 | Nonlinear map `x ↦ x^α mod p` |
| **MDS** | linear layer | matrix × state | Spreads values across all words (Maximal Distance Separable) |

**Fewer rounds** → faster hash but **weaker** security. Bounties often use **reduced** `R_F` / `R_P` so researchers can try real attacks in reasonable time.

Round layout (Poseidon1):

```text
[R_F/2 full rounds] → [R_P partial rounds] → [R_F/2 full rounds]
```

Experiment `03_round_trace.py` prints how “active” the state is after each round (a simple diffusion picture).

---

## What is `vendor/poseidon-tools`?

When you run `pnpm setup`, the repo clones **[khovratovich/poseidon-tools](https://github.com/khovratovich/poseidon-tools)** into `vendor/`. That is the **Ethereum Foundation’s reference Python code** for:

- Implementing Poseidon over KoalaBear (and other fields)  
- **Verifiers** for bounty challenges (check if a submitted solution is valid)  
- Sample search scripts (educational solvers, not magic breakers)

Your experiments **import** that library. Your code in `lib/` and `experiments/` is the thin layer that runs checks and prints explanations.

---

## What each experiment is doing (in human terms)

### `01_field_and_sbox.py`

**Topic:** The math field and the S-box.

Checks that KoalaBear is a valid prime and that cubing `x³` is a **permutation** on the field (every nonzero element has exactly one cube root). That matters because the S-box must be reversible inside the design.

---

### `02_plonky3_vectors.py`

**Topic:** “Does our code match production?”

Runs the permutation on input `[0,1,2,…,15]` and compares the output to **test vectors from Plonky3** (a real ZK library). If this passes, your understanding and the EF reference implementation align with what Stark-style stacks use — not just random numbers.

---

### `03_round_trace.py`

**Topic:** How data spreads through rounds.

Uses a **reduced** instance (`R_F=6`, `R_P=2`) and prints, round by round, how many state words are non-zero. Helps you *see* full vs partial rounds without reading the whole C implementation.

---

### `04_bounty_instances.py`

**Topic:** The 2026 EF bounty problems (parameters only).

Prints the official **round counts** for challenges like **CICO**, **density**, and **collision** and calls the **verifiers** from `poseidon-tools` on toy inputs. It does **not** solve the bounties (that would be research + heavy compute); it shows you know **which problem is which** and how submissions are checked.

**CICO** (simplified): find extra input words so that a special permutation `P⁺` sends fixed constants to zero in the first outputs — related to **preimage**-style attacks.

---

### `05_mds_security_snapshot.py`

**Topic:** Is the linear layer “well behaved”?

The Poseidon paper defines checks (**Algorithm 1**, **Algorithm 2**, minimal polynomial tests) to rule out bad MDS matrices that could leak structure. This script runs those checks on:

- A default **Cauchy** MDS matrix  
- The **Plonky3 circulant** matrix used in production  

Slow checks (Algorithm 3 on many matrix powers) are skipped on purpose; full runs live in `poseidon-tools` tests.

---

### `06_cico_relaxed_search.py`

**Topic:** How bounty verification works for CICO.

Demonstrates the **relaxed verifier** (only the bottom `m` bits of outputs must match). Points you to the official sample searcher in `vendor/poseidon-tools` if you want to try random search yourself.

---

## Folder map

```text
poseidon/
├── README.md              Start here (setup + links)
├── docs/OVERVIEW.md       This guide
├── docs/GLOSSARY.md       Short definitions
├── lib/
│   ├── params.py          Named instances (KoalaBear, bounty RF/RP)
│   ├── trace.py           Step-through of each round
│   └── plonky3_vectors.py Hook into Plonky3 test constants
├── experiments/           Numbered scripts you run
├── tests/                 Quick “still works” checks
├── notes/EXPERIMENTS.md   Your lab notebook (fill this in)
└── vendor/poseidon-tools/ Cloned by setup (official EF code)
```

---

## How this connects to the grant you mentioned

The [Poseidon Short Term Grants 2026](https://esp.ethereum.foundation/applicants/rfp/poseidon_stg_2026) fund **cryptanalysis research** on open problems (resultant attacks, linear layer questions, Fiat–Shamir usage, quantum analysis, etc.). Applicants are expected to:

1. Address a **specific** problem from the [Poseidon Initiative list](https://www.poseidon-initiative.info/#h.igyegrb8v5vn)  
2. Publish **open-source** results  

This repo is **evidence you can operate in that ecosystem**: correct field, correct parameters, reference implementation, verifiers. It is **not** by itself a grant proposal — you still need a research plan and deliverable (report, attack, complexity estimates, etc.). Use `notes/EXPERIMENTS.md` to record what you tried toward that plan.

---

## Suggested reading order

1. This file (`docs/OVERVIEW.md`)  
2. [Poseidon Initiative introduction](https://www.poseidon-initiative.info/) (high-level goals)  
3. Run `pnpm setup && pnpm exp` and read each experiment’s printed output  
4. Skim `vendor/poseidon-tools/README.md` for bounty APIs  
5. Original paper: [Poseidon (ePrint 2019/458)](https://eprint.iacr.org/2019/458) — only when you want design details  

---

## What to do next (if you are learning)

1. Change `R_P` in `lib/params.py` for `POSEIDON31_REDUCED` and re-run `pnpm exp:trace` — watch how more partial rounds change the trace.  
2. Write a paragraph in `notes/EXPERIMENTS.md` after each session (what you ran, what surprised you).  
3. Pick **one** grant research line (e.g. resultants) and add a small script or Sage notebook under `experiments/` when you are ready — that becomes your real “experience” story, not just running demos.
