# Poseidon experiments

A small **learning lab** for [Poseidon](https://eprint.iacr.org/2019/458) / [Poseidon2](https://eprint.iacr.org/2023/323) — the hash functions Ethereum and ZK rollups use inside **zero-knowledge proofs**.

**New here?** Read **[docs/OVERVIEW.md](docs/OVERVIEW.md)** first. It explains what Poseidon is, what each folder does, and what the numbered experiments mean — without assuming cryptography background.

**Terms:** [docs/GLOSSARY.md](docs/GLOSSARY.md)

---

## What this repo is (and is not)

| Yes | No |
|-----|-----|
| Scripts that run the **official** EF reference code ([poseidon-tools](https://github.com/khovratovich/poseidon-tools)) | A from-scratch hash implementation |
| Checks against **Plonky3** test vectors (real ZK stack) | Production-ready crypto for your app |
| Practice with **2026 bounty parameters** (KoalaBear, `t=16`) | A finished grant proposal or bounty solve |
| A place to log **your** research in `notes/` | Poseidon2-heavy work yet (mostly Poseidon1 here) |

It was set up to support interest in the [Ethereum Foundation Poseidon Short Term Grants (2026)](https://esp.ethereum.foundation/applicants/rfp/poseidon_stg_2026): open cryptanalysis on problems listed on the [Poseidon Initiative](https://www.poseidon-initiative.info/#h.igyegrb8v5vn).

---

## Quick start

```bash
pnpm setup          # clone poseidon-tools → vendor/ + Python venv
pnpm test           # quick checks (Plonky3 vector match)
pnpm exp            # run all six experiments (~2s)
pnpm exp:trace      # one experiment, e.g. round-by-round trace
```

Requires: **Python 3.10+**, **git**. `pnpm` is optional (`bash scripts/setup.sh`, `bash scripts/run.sh python experiments/01_field_and_sbox.py`).

---

## Experiments (short)

Full explanations: [docs/OVERVIEW.md#what-each-experiment-is-doing-in-human-terms](docs/OVERVIEW.md#what-each-experiment-is-doing-in-human-terms).

| # | Script | In one line |
|---|--------|-------------|
| 01 | `01_field_and_sbox` | KoalaBear prime and why `x³` works as S-box |
| 02 | `02_plonky3_vectors` | Our permutation matches Plonky3’s published output |
| 03 | `03_round_trace` | Watch full vs partial rounds mix the state |
| 04 | `04_bounty_instances` | 2026 EF bounty settings + verifier smoke tests |
| 05 | `05_mds_security_snapshot` | MDS matrix security checks from the Poseidon paper |
| 06 | `06_cico_relaxed_search` | How the CICO bounty verifier works |

---

## Repo layout

```text
docs/          OVERVIEW (start here), GLOSSARY
lib/           parameters, round tracer, Plonky3 hooks
experiments/   runnable scripts
tests/         regression smoke tests
notes/         your lab notebook → notes/EXPERIMENTS.md
vendor/        poseidon-tools (created by setup, gitignored)
```

---

## Links

- [Poseidon Initiative — problems & bounties](https://www.poseidon-initiative.info/#h.igyegrb8v5vn)
- [ESP RFP — Poseidon STG 2026](https://esp.ethereum.foundation/applicants/rfp/poseidon_stg_2026) (apply by **Jun 1, 2026**)
- [poseidon-tools](https://github.com/khovratovich/poseidon-tools) (verifiers & reference implementation)
- [Attack survey (PDF)](https://drive.google.com/file/d/1bqmIk5I8s-4S9TQJO0xk26fnSSU0q_Hx/view?usp=sharing)

---

## License

MIT — experimental/educational only; not for production cryptography.
