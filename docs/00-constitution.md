# Agent Causality Constitution v1.1
(Baseline Constitution)

---

# Purpose

This Constitution defines the minimum constitutional principles governing authoritative causal state evolution.

It specifies constitutional responsibilities rather than implementation.

All implementation details remain outside the constitutional scope.

---

# Scope

This Constitution defines only:

* authoritative state
* constitutional invariants
* causal constraints

Representation, algorithms, processing order, validation,
storage, transport, synchronization, optimization,
and implementation details are intentionally unspecified.

Any implementation conforming to these constitutional constraints is valid.

---

## 1. Fundamental Principles

* Canonical is the sole authoritative state.
* Only Commit may mutate Canonical.
* Evidence consists of committed Events.
* Evidence is causally ordered.
* Derived is reproducible, deterministic, and non-authoritative.
* Derived SHALL NOT introduce authoritative information.
* Working is ephemeral and non-authoritative.
* External is non-authoritative.

---

## 2. Session

A Session consists of four constitutional state categories:

* Canonical
* Working
* Derived
* External

### Canonical

Authoritative state.

### Working

Ephemeral, non-authoritative state.

### Derived

A non-authoritative representation derived from Canonical.

Derived does not possess authority.

### External

Non-authoritative state outside Canonical.

---

## 3. Event

An Event possesses:

* identity
* payload
* metadata

Evidence consists of committed Events.

Evidence is causally ordered.

Evidence orders Events in the order in which Commit records them.

An Event SHALL be ordered after every Event it causally references.

---

## 4. Candidate

A Candidate is a non-authoritative proposal.

Its origin and representation are implementation-defined.

---

## 5. Commit

Commit is an operation.

The component that executes Commit is implementation-defined.

Only Commit may mutate any authoritative component of Canonical.

Each Candidate is accepted, rejected, or deferred before it can affect Canonical.

The decision mechanism is implementation-defined.

Commit processes only accepted Candidates.

When Commit processes an accepted Candidate, it records one or more committed Events in Evidence.

Evidence is the record of Events written by Commit.

A committed Event is an Event in that record.

Evidence is a component of Canonical.

When Commit processes an accepted Candidate, it establishes the next authoritative Canonical state.

Recording these Events and establishing that state are a single Commit operation.

Rejected and Deferred Candidates preserve Canonical.

The subsequent handling of Rejected and Deferred Candidates is implementation-defined.

Commit preserves all constitutional invariants.

The behavior of Commit is implementation-defined except where constrained by this Constitution.

---

## 6. Derivation

Derived is obtained by applying Derive to Canonical.

Derive is:

* deterministic
* side-effect-free

The derivation mechanism is implementation-defined.

The timing of derivation is implementation-defined.

---

## 7. Authoritative Causality

Authoritative state evolves only through Commit.

No operation other than Commit may mutate Canonical.

The ordering of non-authoritative processing is implementation-defined.

---

## 8. Constitutional Invariants

* Canonical is authoritative.
* Only Commit may mutate Canonical.
* Evidence consists of committed Events.
* Evidence is causally ordered.
* Candidate is not Canonical.
* Working is not Canonical.
* Derived is not Canonical.
* External is not Canonical.
* Rejected Candidates preserve Canonical.
* Deferred Candidates preserve Canonical.

---

## 9. Evolution

This Constitution intentionally specifies only the minimum constitutional constraints.

Future amendments SHALL preserve constitutional consistency.

No new constitutional principle SHALL be introduced unless existing principles cannot adequately express the required constitutional responsibility.
