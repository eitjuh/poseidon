# Glossary

Quick definitions for terms used in this repo and in EF Poseidon materials.

**Arithmetic-friendly hash (AOH)**  
Hash designed to be cheap inside prime-field arithmetic circuits (ZK proofs), unlike SHA-256.

**CICO**  
“Constrained Input Constrained Output” — bounty problem: find inputs so the first outputs of a modified permutation match fixed values (preimage-flavored).

**Compression mode**  
Hash mode: one permutation on a full `t`-word state, then feedforward; used in several 2026 bounties.

**Density problem**  
Bounty: find an input with some zero positions such that hash outputs encode only those indices (structured relation).

**Diffusion**  
How fast changes in one state word affect others; full rounds mix all words; partial rounds mix via MDS but S-box only one word.

**EF / EFPG**  
Ethereum Foundation / Ethereum Foundation Poseidon Group — runs the initiative, bounties, and grants.

**Fiat–Shamir**  
Turn an interactive proof into a non-interactive one by hashing transcripts to get random challenges; grant topic asks about attacks when Poseidon is that hash.

**Full round**  
Add round constants → S-box on **all** `t` words → MDS.

**KoalaBear**  
Prime `p = 2^31 - 2^24 + 1`; common field for Poseidon-31 in 2026 EF challenges.

**MDS matrix**  
Linear layer with maximal branch number; spreads linear combinations across the state.

**Partial round**  
Add constants → S-box on **first word only** → MDS; cheaper in circuits.

**Permutation**  
Bijective map on `t` field elements; core of Poseidon before sponge/compression wrapping.

**Plonky3**  
ZK toolkit that ships KoalaBear Poseidon test vectors this repo checks against.

**Poseidon1 / Poseidon2**  
First paper (2019) vs improved design (2023); bounties here are mostly Poseidon1 over KoalaBear.

**Poseidon-31**  
Nickname for Poseidon instances over ~31-bit fields (KoalaBear or M31), `t = 16`, often `α = 3`.

**R_F, R_P**  
Count of full and partial rounds; security vs performance knob.

**Resultant attack**  
Algebraic method to eliminate variables from polynomial systems; grant topic for Poseidon-like primitives.

**S-box**  
Nonlinear layer, here `x ↦ x^α mod p` with `α = 3` on KoalaBear.

**Sponge**  
Absorb input in blocks into state, permute, squeeze output; alternative to compression mode.

**STG**  
Short Term Grants — EF RFP you linked for 2026 cryptanalysis funding.

**t**  
State width (number of field elements in the permutation).

**Verifier**  
Script that checks whether a candidate bounty solution satisfies the published equations (in `poseidon-tools/bounties/`).

**Zero-test problem**  
Bounty: find a polynomial whose coefficients hash to a root of that polynomial (structured FS-related relation).
