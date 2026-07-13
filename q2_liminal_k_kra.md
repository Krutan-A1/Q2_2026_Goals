# Q2 2026 — Liminal-K 3.0 Business Outcomes

**Epic context:** Taiga Epic #1 (Software Developments), Epic #353 (Firmware — Tilt Alarm)  
**Business intent:** Live Liminal-K sites have trustworthy alerts, usable controls, audit-ready logs, and stable controllers.

---

## Outcome 1 — Operators Trust Chain Cut and Disconnect Alerts [P0]

| Field | Detail |
|---|---|
| **What changes for the business** | Security staff see and hear the right alert when a sensor link drops — no silent failures, no false cuts |
| **Success Measure** | Direct-connect demo: disconnect icon appears, audio plays, no false chain-cut during stable connection |
| **Proof of Closure** | Site operator or TPS sign-off on alert walkthrough |
| **Owner** | Aakash |
| **Acceptance** | TPS / Site SPOC |

**Open evidence gaps:** #404, #403, #386, #388 — all **New**.

---

## Outcome 2 — Relay Control Usable Under Live Operations [P1]

| Field | Detail |
|---|---|
| **What changes for the business** | Operators toggle relays confidently without pressing the wrong control or seeing wrong state |
| **Success Measure** | 6-relay panel matches physical relay state in real time; layout approved by TPS |
| **Proof of Closure** | TPS usability sign-off |
| **Owner** | Aakash |
| **Acceptance** | TPS |

**Open evidence gap:** #402 — **New**.

---

## Outcome 3 — Audit-Ready Logging for Security Reviews [P1]

| Field | Detail |
|---|---|
| **What changes for the business** | Solutions and auditors export, filter, and trust log data for compliance conversations |
| **Success Measure** | Unified log format with loading states, multi-level filters, CSV/XLSX export, and intrusion/acknowledge/reset records captured |
| **Proof of Closure** | Solutions export demo + auditor sample accepted |
| **Owner** | Krutan |
| **Acceptance** | Solutions |

**Open evidence gaps:** #410–#405, #284, #389 — all **New**.

---

## Outcome 4 — Controller Stable for Continuous Site Operation [P0]

| Field | Detail |
|---|---|
| **What changes for the business** | No controller hangs or reboots required due to log database growth |
| **Success Measure** | 72-hour continuous operation: memory below 70%; automated log pruning active |
| **Proof of Closure** | Soak test report |
| **Owner** | Krutan |
| **Acceptance** | QA + TPS |

**Open evidence gap:** Clock/date sync (#349) — **New** (hardware battery dependency noted).

---

## Outcome 5 — Remote Vigil Access for India Deployments [P1]

| Field | Detail |
|---|---|
| **What changes for the business** | Solutions can access Vigil at cellular-only sites in India without on-site IT |
| **Success Measure** | Successful remote session over IoT SIM with secure tunnel in test environment |
| **Proof of Closure** | Solutions connectivity sign-off |
| **Owner** | Niraj |
| **Acceptance** | Solutions |

**Open evidence gap:** #108 — **New**. Annual Plan marks M2M development complete; Sanjan testing remains.

---

## Outcome 6 — Modbus Demonstration Tool for SI Partners [P1]

| Field | Detail |
|---|---|
| **What changes for the business** | System integrators prove PLC integration to customers without full hardware lab |
| **Success Measure** | Simulator demo accepted by Solutions for customer-facing presentations |
| **Proof of Closure** | Solutions demo sign-off |
| **Owner** | Krutan |
| **Acceptance** | Solutions / TPS |

**Open evidence gap:** #126 (post-production ID write) — **New**.

---

## Outcome 7 — Camera Presets Reliable at Sanjan [P1]

| Field | Detail |
|---|---|
| **What changes for the business** | Automated camera tours work at Sanjan without manual repositioning |
| **Success Measure** | Preset save/recall and tour sweep pass verification log |
| **Proof of Closure** | Solutions site confirmation |
| **Owner** | Aakash |
| **Acceptance** | Solutions |

**Open evidence gap:** #395 — **New**.

---

## Epic #1 — Carry-Over Context (Not Q2 Closure Items)

Epic #1 contains 22 user stories spanning prior quarters. Several are **Done** or **Ready for test** (pin-point algorithm, VMS integrator, Vigil UI updates). Q2 management focus stays on the seven outcomes above — not reopening completed epic scope.

Epic #353 (Firmware — Tilt Alarm) is **New** with one open story. Track separately under hardware/firmware roadmap unless escalated to P0.

---

## Q2 Closure Summary

| Outcome | Priority | Status |
|---|---|---|
| Trustworthy chain/disconnect alerts | P0 | Open |
| Relay control usability | P1 | Open |
| Audit-ready logging | P1 | Open |
| Controller stability | P0 | Open |
| India cellular remote access | P1 | Open |
| Modbus SI demonstration tool | P1 | Open |
| Sanjan camera presets | P1 | Open |

---

*189 total Liminal-K issues in Taiga; 111 already Closed. Management tracks outcomes — not closed-issue percentage.*
