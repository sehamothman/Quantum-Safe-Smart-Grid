
# Quantum-Safe Smart Grid Security

## 1. Architecture

The smart grid consists of a physical power network and a digital communication network. This research focuses on securing communications between the control center and substations using hybrid Quantum Key Distribution (QKD) and Post-Quantum Cryptography (PQC).

```mermaid
flowchart TD
    G[Power Generation] -->|Power lines| S[Substations]
    S -->|Distribution lines| U[Consumers]
    C[Control Center] <-->|Proposed hybrid QKD-PQC| S
    S <-->|Digital communication| M[Smart Meters]
    M ---|Metering| U
```

## 2. Research Question

How can hybrid QKD-PQC secure digital communications between smart-grid substations and a control center?

## 3. Current Progress

- [x] Study of smart grid fundamentals and architecture.
- [x] Preliminary literature review of four relevant research papers.
- [x] Identification of potential research gaps and research directions.
- [ ] Refinement of the proposed security architecture.
- [ ] Implementation and simulation.
- [ ] Security and performance evaluation.
