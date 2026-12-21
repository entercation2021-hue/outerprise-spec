# Knowledge Library index

[Specification home](README.md) · [Entercation ecosystem](https://github.com/entercation2021-hue/Entercation-AI-Frameworks) · [Micro and Macro receipts](blocks/micro-macro-receipts.md) · [Outerprise and enterprise integration comparison](https://doi.org/10.5281/zenodo.24305668)

This index lists the current draft alignment surface and the supplied authoritative examination-book artifact. It deliberately distinguishes repository file-integrity hashes from the Outerprise architecture’s Pair Key and Dual Attestation concepts.

1. [Integration Paradox](blocks/integration-paradox.md) — Explains why integration does not collapse content identity, claimed time, institutional receipt, or sponsor/project identity binding.
2. [Pair Key / Dual Attestation](blocks/pair-key-dual-attestation.md) — Defines Pair Key as the 128-hex concatenation of sponsor and project identity hashes, and keeps it separate from any Dual Attestation recipe.
3. [OPD](blocks/opd.md) — Defines OPD’s current-board and earlier-vocabulary expansions and rejects the obsolete “Proof Document” expansion.
4. [Outer-Gration](blocks/outer-gration.md) — Describes an outward delivery boundary where a package leaves one system without inheriting authority from the destination.
5. [Claimed Time vs. Institutional Receipt](blocks/claimed-time-vs-receipt.md) — Separates event time claimed by a sender from time evidenced by a receiving institution.
6. [Evidence Delivery Contract](blocks/evidence-delivery-contract.md) — Provides a minimal protocol and verification checklist for delivery without overclaiming.

7. [Micro and Macro receipts](blocks/micro-macro-receipts.md) — Follows individual evidence into an organizational aggregate and delivered package.

## Identity, indexing, and what the evidence proves

- **Denominator:** 25 draft families, 43 exact revisions in the IETF Datatracker, and 41 Zenodo-listed revisions. The README table lists all 43 Datatracker revisions; 41 are Zenodo-listed and 2 have no Zenodo deposit verified.
- **OpenAlex:** The Vince Jones author profile [A5160989399](https://openalex.org/authors/A5160989399) is claimed and ORCID-linked, currently showing 30 works and 11 citations (30/11), verified 21 December 2026.
- **Semantic Scholar:** A support request has been sent to list Vince E. Jones for differentiation, and the work is not yet indexed there. Semantic Scholar indexing should not be described as live.
- **Framing:** Identity proves that peer review occurred and connects the acknowledged record to its SHA-256. It does not prove truth, and it is not endorsement or adoption.

## Canonical and examination materials

- [Canonical Knowledge Library compilation](canonical/knowledge-library.md)
- [Authoritative 105-page Examination Edition PDF](book/Surprise_Outerprise_Examination_Edition_105_Pages.pdf)
- [Short draft alignment note](book/surprise-outerprise-examination-edition.md) — a companion, not the original book.
- [Repository file-hash manifest](digests/canonical-digests.json)
- [TRUST.md](TRUST.md) — three-layer carve-out and non-inheritance language.
- [CITATION.cff](CITATION.cff)
- [LICENSE](LICENSE)

## 21 Dec 2026 09:26:18 EST — Konrad Gruszka C-Mail transport-integrity Accept (current; supersedes "six peers, all acceptance WITHHELD, no Accept" lines above)

- **Exact verdict, Konrad Gruszka, b7n0de, 21 Dec 2026 09:26:18 EST: Transport integrity — Accept. Contents — Not assessed, as before.**
- Package as received from the link: **119,808 bytes**, SHA-256 `bdf45d481eb0121ff8499d5e46329d6e53eb89d65c3372a30c53098cc45b177d`, matching the digest stated in the C-Mail sent 09:12Z (04:12 EST). He hashed the received package **without opening it**; no byte differs from the stated digest/size.
- Fail-closed rule stated by Konrad: a single changed byte would give a different digest; he would **not accept** that copy and would ask for the bytes again / a new copy, with his own verdict on the new copy. Silence, Not assessed, a question, or an away notice is still never acceptance.
- **Significance:** this is the **first external C-Mail transport Accept**. An independent peer retrieved the package through the delivered link, hashed the exact received bytes unopened, matched size and SHA-256 to the sender-stated digest, and explicitly accepted that transport-integrity layer. C-Mail therefore works for transport integrity in a real external loop, not only in Vince's 20 Dec synthetic self-acceptance (98 seconds, receipt only).
- **Exact split of layers:** transport integrity **ACCEPTED by Konrad only (1 of 6 peers)**; contents acceptance **WITHHELD / Not assessed for all six** — Konrad contents Not assessed as before, Tokachi Kamimura Not assessed, Jon Geater (SCITT Co-Chair) acceptance WITHHELD pending reply, Xavier Goshi no reply, Michael Richardson no reply, Pierre-Antoine Champin away until 4 Jan 2027, no substantive reply. The other five peers' acceptance remains WITHHELD.
- **What this does not prove:** contents, truth, endorsement, adoption, authorization, production authority, SOC validation, durable custody, or acceptance of the September 29 artifact/seal contents. Authorization and Acceptance remain separate; transport Accept is not content acceptance.
- Konrad's separate September 29 scope is unchanged and exact: D rebuilt byte-for-byte from the packet, ML-DSA-87 signature verified over D with the packet public key (pyca, one implementation in that reproduction), 64,752 mutations rejected; supplied verifiers read, not run; artifact and fingerprints not recomputed by him. The transport hash above does not extend that scope.
- Tokachi Kamimura acknowledgement remains exactly and only: "Thanks to Tokachi Kamimura for comments on the reporting terminology."
- No reply email was sent for this update.
