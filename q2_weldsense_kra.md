# Q2 2026 — WeldSense Business Outcomes

**Epic context:** Taiga Epic #141 (Vigil UI/Backend), Epic #204 (Simulator)  
**Business intent:** WeldSense is deployable, supportable, and handover-ready for Solutions and Service teams.

---

## Outcome 1 — WeldSense Recognized as a Complete Vigil Product [P0]

| Field | Detail |
|---|---|
| **What changes for the business** | Operators and installers treat WeldSense the same as FenSense/Liminal-K — no "second-class" product experience |
| **Success Measure** | TPS confirms feature parity walkthrough passed: icon, arm/disarm zones, notifications, IP configuration |
| **Proof of Closure** | Signed TPS parity checklist |
| **Owner** | Aakash |
| **Acceptance** | TPS |

**Open evidence gaps (from Taiga):** Default IP config (#385), Arm Zone (#382), log branding (#381) — all still **New**.

---

## Outcome 2 — Zero False or Duplicate Alerts in Live Operations [P0]

| Field | Detail |
|---|---|
| **What changes for the business** | Installers configure triggers once; operators never see double alarms for the same event |
| **Success Measure** | Acceptance test: duplicate trigger attempt blocked; trigger actions fire correctly on intrusion |
| **Proof of Closure** | Test log with zero duplicate events across 10 configured sensors |
| **Owner** | Niraj |
| **Acceptance** | TPS + Solutions |

**Open evidence gaps:** #391, #388, #390, #389 — all **New**.

---

## Outcome 3 — Operators Can Diagnose Sensor Health Without R&D [P1]

| Field | Detail |
|---|---|
| **What changes for the business** | Site operators read live and historical weld-zone data and return to the map without losing context |
| **Success Measure** | Properties panel shows live KP values and historical threshold graphs; map centers on sensor after closing detail view |
| **Proof of Closure** | TPS operator walkthrough sign-off |
| **Owner** | Aakash |
| **Acceptance** | TPS |

**Open evidence gaps:** #387, #383, #384, #349 — mostly **New**; #348, #349 **In progress**.

---

## Outcome 4 — Redundant Cut Detection Trusted for Field Claims [P0]

| Field | Detail |
|---|---|
| **What changes for the business** | Sales and Solutions can claim redundant failover detection with documented proof |
| **Success Measure** | 100% detection rate on physical cut simulation under channel redundancy |
| **Proof of Closure** | Signed test sheet from office redundant setup |
| **Owner** | Krutan |
| **Acceptance** | QA + TPS |

**Open evidence gaps:** Physical test (#202) **Ready for test**; hardware procurement (#199) **Ready for test**; scanning conflict (#386) **New**.

---

## Outcome 5 — Formal WeldSense Handover to Solutions [P0]

| Field | Detail |
|---|---|
| **What changes for the business** | Solutions and Service own WeldSense deployments without depending on R&D for every site issue |
| **Success Measure** | All 7 HOTO stages complete: Testing → Documentation → Tutorials → Training → Assessment → Handover → TPS Acknowledgment |
| **Proof of Closure** | Written TPS sign-off document |
| **Owner** | Niraj |
| **Acceptance** | TPS |

**Open evidence gaps:** Training (#197) **Needs Info** — blocker for closure.

---

## Outcome 6 — Simulator Ready for Customer Demonstrations [P1]

| Field | Detail |
|---|---|
| **What changes for the business** | Sales and Solutions demo WeldSense/Liminal-K redundant and non-redundant behavior without full hardware kit |
| **Success Measure** | Simulator passes acceptance test; training and handover stages complete |
| **Proof of Closure** | Demo recording + handover acknowledgment |
| **Owner** | Aakash |
| **Acceptance** | Solutions |

**Taiga Epic #204 status:** Architecture and core development **Done**; additional features, training, and testing still open.

---

## Q2 Closure Summary

| Outcome | Priority | Status |
|---|---|---|
| Complete Vigil product experience | P0 | Open |
| Zero duplicate/broken alerts | P0 | Open |
| Operator self-service diagnostics | P1 | Open |
| Redundant detection proof | P0 | Partially evidenced |
| Formal HOTO to Solutions | P0 | Blocked (training) |
| Customer demo simulator | P1 | Partially complete |

---

*Taiga issue numbers are internal tracking references. Management reviews the outcomes above — not individual bug status.*
