# Day 1 — Foundations of Trust

**Cepheid: Universal Trust Infrastructure Research**
**Tier: Open (Public)** · **Status: Draft v0.1** · **Date: 2026-12-20**

## 0. Purpose

This document is the Day 1 deliverable of the seven-day Cepheid research sprint: a
formal definition proposal and foundational terminology for "trust," built from an
independent survey of six fields — cybersecurity, cryptography, distributed systems,
economics, safety engineering, and philosophy — rather than from any single domain's
convention. It is the evidentiary base for **H1**: that fundamentally different
technological systems may share a common set of trust requirements even when their
implementations and assurance mechanisms differ.

Everything below is labeled as one of: **established** (sourced from the literature),
**proposed** (our synthesis, not yet validated), or **open** (unresolved, carried
forward). No claim in this document should be read as settled science.

## 1. Trust across six disciplines

### 1.1 Cybersecurity — trust as something to be eliminated by default

NIST SP 800-207 defines zero trust architecture around the principle that no asset,
account, or session receives implicit trust based on network location or ownership;
authentication and authorization are discrete, per-session decisions made before
access to any resource is granted. NIST SP 800-160 Vol. 2 sharpens this further:
a zero-trust security model removes implicit trust in *any single* element or
service and instead requires continuous, real-time verification from multiple
sources before granting access. The discipline's working definition of trust is
therefore mostly negative — trust is the residual, minimized quantity left over
after verification, not a default state.

### 1.2 Cryptography — trust as an assumed, not derived, anchor

RFC 5914 and NIST's PKI glossary define a **trust anchor** as an authoritative
entity for which trust is assumed rather than derived — in X.509 PKI, a root
certificate authority's self-signed certificate. Every other certificate's
legitimacy is established by tracing a cryptographically verifiable **chain of
trust** back to that anchor. Crucially, the anchor itself cannot be verified from
within the system; its trustworthiness is an axiom the system is built on, not a
conclusion it reaches. Compromise of the anchor invalidates every certificate
chained to it, which is why anchors are deliberately isolated and hardware-protected
rather than treated as ordinary system components.

### 1.3 Distributed systems — trust as tolerance for deceptive, not just silent, failure

The Byzantine fault literature (Lamport, Shostak & Pease, 1982; Castro & Liskov's
Practical BFT, 1999) defines a Byzantine fault as a fault that can present
*different* symptoms to *different* observers — a component can appear both
failed and functioning depending on who is asking, including by actively lying.
Byzantine fault tolerance is the property that lets a system reach correct
consensus despite a bounded fraction of components behaving arbitrarily or
maliciously (classically, tolerating *f* faulty nodes requires at least *3f+1*
total). This discipline contributes something the other five mostly assume away:
a formal treatment of trust breakdown that is adversarial and inconsistent across
observers, not merely probabilistic or binary.

### 1.4 Economics — trust as a substitute for costly verification

Arrow (1973) observed that an element of trust is present in virtually every
economic transaction. Coleman (1990) formalizes trust as a subclass of risk-taking:
a trustor places resources at a trustee's disposal because the trustor's own
outcome now depends on the trustee's subsequent, unverified performance.
Williamson's transaction-cost economics treats trust as a mechanism that lowers
the cost of cooperation by substituting for monitoring, contracting, and
enforcement — the trustor accepts some probability of opportunism in exchange for
not having to pay the full cost of guaranteeing the trustee's behavior. Trust
here is explicitly economic: a cost/risk trade-off, not a moral or emotional state.

### 1.5 Safety engineering — trust as a structured, evidenced argument

Safety and assurance-case literature (UK Def Stan 00-56; ISO 26262; the Goal
Structuring Notation community standard) converges on a near-identical definition:
an assurance case is a reasoned, structured argument, supported by a body of
evidence, that a system will behave as claimed for a defined application in a
defined environment. GSN decomposes this into claims (goals), the context that
scopes each claim, the strategy used to break a claim into sub-claims, and
terminal evidence ("solutions") that grounds the argument. This discipline
contributes the clearest operational template for **how** a trust claim is
actually verified and documented, rather than what trust *is*.

### 1.6 Philosophy — trust as accepted vulnerability to another's will

The philosophical literature (Baier, 1986; Luhmann, in Gambetta's *Trust: Making
and Breaking Cooperative Relations*, 1988; the Stanford Encyclopedia of
Philosophy's entry on Trust) treats trust as more than reliance: a trustor accepts
vulnerability to *betrayal*, not mere disappointment, by relying on a trustee's
believed competence and — critically — their *willingness*, grounded in some
motive such as goodwill. Luhmann goes further: trust is inherently an acceptance
of risk, to the point that calling trust "risky" is close to redundant. The SEP
entry notes something important for Cepheid specifically: non-interpersonal
"trust" — in institutions, in science, in robots — is generally held to be
coherent only insofar as it shares the structural features of interpersonal trust.
That is a live caution against assuming trust in a purely technical system is the
same kind of thing as trust between people, rather than a useful analogy borrowed
from it.

## 2. Cross-disciplinary pattern extraction (proposed)

Reading the six summaries side by side, the same structural skeleton recurs,
even though no source defines it this way explicitly:

| Element | Cybersecurity | Cryptography | Distributed systems | Economics | Safety eng. | Philosophy |
|---|---|---|---|---|---|---|
| Delegation under incomplete verification | per-session auth replaces blanket trust | chain validates downstream without re-deriving the anchor | consensus must hold despite unverifiable node intent | trustor can't fully monitor trustee | evidence is never total proof | trustor can't monitor without ceasing to trust |
| An assumed, non-derived anchor | trust store / policy engine | root CA / trust anchor | the *3f+1* honesty assumption | reputation / enforceable norms | top claim's context | trustee's presumed goodwill |
| Defined scope/context | per-resource, per-session | per-certificate chain | per-protocol fault model | per-transaction | per-claim context node | per-relationship |
| Evidence requirement | continuous verification signals | cryptographic signatures | message authentication | track record / signaling | GSN solutions | grounds for "warranted" trust |
| Exposure to betrayal, not just failure | compromised credential looks valid | anchor compromise invalidates silently | Byzantine node lies, doesn't just crash | opportunism | unsafe system looks "argued safe" | betrayal vs. mere disappointment |
| Revisability / revocation | continuous, not one-time | certificate revocation, expiry | reconfiguration after detected fault | contract renegotiation | living safety case | trust can be withdrawn |
| Human/organizational accountability trace | policy owner | CA operator | protocol designers/operators | contracting parties | certifying authority | the trustee as a responsible agent |

Six independently developed fields converge on the same seven elements. That
convergence is evidence *for* H1 — it suggests these are not domain-specific
accidents but structural requirements of any system in which one party must act
on another's behavior without full verification. It is not, by itself, proof: the
fields overlap because they all ultimately model delegation among agents (human
or human-designed), so convergence may partly reflect a shared ancestor concept
rather than independent discovery. This caveat is carried to Day 4 as an open
assumption to be stress-tested.

## 3. Formal definition proposal (proposed, not established consensus)

No single source in this survey offers a cross-domain formal definition of trust;
each field defines it for its own purposes. The following is Cepheid's own
synthesis, offered as a working hypothesis to be challenged through the rest of
the sprint, not as settled terminology:

> **Trust** is the bounded delegation, by a **trustor**, of reliance on a
> **trustee** — human, organizational, or technical — to act within a specific
> **claim** and **context**, where that delegation (a) is grounded in some
> **trust anchor** whose own legitimacy is assumed rather than further derived
> within the system, (b) substitutes for verification the trustor cannot or will
> not perform directly, (c) is supported by **evidence** sufficient to make the
> delegation *warranted* rather than merely asserted, (d) exposes the trustor to
> the risk that the trustee's actual behavior — including deceptive or
> inconsistent behavior — diverges from the claim, and (e) remains **revisable**
> as new evidence or changed conditions arise, without eliminating the human or
> organizational party ultimately accountable for the trustee's behavior.

## 4. Foundational terminology (proposed working glossary)

- **Trustor** — the party extending trust and bearing the resulting risk.
- **Trustee** — the party, system, or component being trusted.
- **Claim** — the specific proposition being trusted (e.g., "this component will
  not exceed its authorized safety boundary"), never trust in the abstract.
- **Context** — the defined environment and conditions under which the claim is
  scoped; a claim is meaningless outside its context.
- **Trust anchor** — the element whose legitimacy is assumed, not derived, within
  the system under analysis; every chain of verification terminates here.
- **Evidence** — the verifiable basis that makes a claim warranted rather than
  merely asserted; the quality bar that separates trust from blind faith.
- **Delegation gap** — the portion of the trustee's behavior the trustor cannot
  directly verify and must therefore trust; the irreducible risk surface.
- **Byzantine exposure** — the possibility that the trustee's divergence from the
  claim is adversarial and presents inconsistently to different observers, not
  merely a random or silent failure.
- **Revocation / revisability** — the mechanism by which trust, once extended, can
  be withdrawn or downgraded in light of new evidence.
- **Accountability trace** — the identifiable human or organizational party
  ultimately responsible for a trustee's behavior; proposed as the property that
  keeps "trust" from collapsing into a purely mechanical reliability metric.

## 5. What this document does not resolve (open)

- Whether the seven-element pattern in §2 is necessary *and* sufficient, or just
  necessary — i.e., whether something is missing that only shows up once we reach
  the non-classical domains (BCI, synthetic biology, quantum sensing) in Day 3.
- Whether "accountability trace" can ever be meaningfully formalized for fully
  autonomous AI agents, or whether it necessarily degrades as autonomy increases —
  this is close to the Human-AI fundamental question in the H1 domain table and is
  deliberately deferred rather than answered here.
- Whether a single cross-domain trust primitive is actually implementable, or
  whether §2's convergence is better explained as shared ancestry in delegation
  theory rather than a discoverable universal structure. Carried to Day 4.

## 6. References

- NIST SP 800-207, *Zero Trust Architecture*. https://doi.org/10.6028/NIST.SP.800-207
- NIST SP 800-160 Vol. 2 Rev. 1 / CSRC Glossary, *Zero Trust Architecture*. https://csrc.nist.gov/glossary/term/Zero_Trust_Architecture
- Wallace, Ashmore & Housley, RFC 5914, *Trust Anchor Format*, IETF, 2010. https://en.wikipedia.org/wiki/Trust_anchor
- NIST SP 800-57 Part 1 Rev. 5 / CSRC Glossary, *Trust anchor*. https://csrc.nist.gov/glossary/term/trust_anchor
- Lamport, Shostak & Pease (1982); Castro & Liskov, *Practical Byzantine Fault
  Tolerance*, OSDI 1999. https://en.wikipedia.org/wiki/Byzantine_fault
- Arrow, K. (1973), cited in Falcone & James, discussion of trust in economic
  transactions. https://econwpa.ub.uni-muenchen.de/econ-wp/mic/papers/0202/0202002.pdf
- Coleman, J. (1990), *Foundations of Social Theory*, Harvard University Press
  (as discussed in Williamson, 1993, *Opportunism and its Critics*).
- Williamson, O. (1993), *Calculativeness, Trust, and Economic Organization*,
  Journal of Law & Economics 36.
- UK Ministry of Defence, Def Stan 00-56; ISO 26262 safety-case definition;
  Goal Structuring Notation Community Standard. https://en.wikipedia.org/wiki/Safety_case
- Weinstock, C., *Assurance Cases and Confidence*, SEI/CMU Blog.
  https://www.sei.cmu.edu/blog/assurance-cases-and-confidence/
- Baier, A. (1991), *Trust*, The Tanner Lectures on Human Values, Princeton
  University. https://tannerlectures.test.utah.edu/_resources/documents/a-to-z/b/baier92.pdf
- Luhmann, N., in Gambetta, D. (ed.) (1988), *Trust: Making and Breaking
  Cooperative Relations*, Basil Blackwell.
- Stanford Encyclopedia of Philosophy, *Trust*. https://plato.stanford.edu/entries/trust/

---
*Next: Day 2 — Existing Trust Architectures (PKI, Web of Trust, zero-trust,
confidential computing, hardware roots of trust, decentralized identity).*
