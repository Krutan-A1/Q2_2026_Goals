# Q2 2026 — Software Team Outcome Plan

**Team:** Software  
**Members:** Niraj Rana, Krutan Lakeshri, Aakash Sharma  
**Quarter:** Q2 2026 (Apr–Jun)  
**Last Updated:** July 12, 2026  
**Planning Lens:** Outcome delivery with formal acceptance — not activity tracking.

---

## 1. How This Quarter Is Measured

Management reviews **business results**, not engineering effort. Each item below states:

| What we track | What we do *not* track |
|---|---|
| Customer/site impact | Lines of code or hours spent |
| Acceptance by TPS / Solutions / client | Internal task completion |
| Certification, handover, or revenue enablement | Tooling or framework choices |
| Measurable proof at closure | Technical implementation detail |

**Light governance (inspired by PMP, adapted for R&D):**

- **Initiation:** Scope locked to stabilization, integration closure, security, and handover — no new feature development.
- **Planning:** Outcomes grouped into a Milestone Achievement Plan with named acceptance owners.
- **Execution:** Owners deliver proof; team supports closure evidence.
- **Monitoring:** Bi-weekly review against outcome status — *On Track / At Risk / Blocked / Done* — not task burn-down.
- **Closure:** Formal HOTO with written sign-off before an outcome is marked complete.

---

## 2. Q2 Outcome Dashboard

| # | Business Outcome | Owner | Priority | Acceptance Owner | Status |
|---|---|---|---|---|---|
| 1 | VMS integrations accepted for live customer deployments | Aakash, Krutan | — | TPS / Solutions | **Done (Q1 carry-over)** |
| 2 | WeldSense ready for Solutions handover and field rollout | Aakash, Niraj, Krutan | P0 | TPS | Open |
| 3 | FenSense site reliability and security posture restored | Niraj, Aakash | P0 | TPS + VAPT reviewer | Open |
| 4 | Liminal-K 3.0 operator confidence at live sites | Aakash, Krutan, Niraj | P0 | TPS / Site SPOC | Open |
| 5 | Vigil performance acceptable for KSA multi-stream client | Aakash | P1 | Client SPOC (Ahmed) | Open |
| 6 | Camera tours and presets working at Sanjan | Aakash | P1 | Solutions | Open |
| 7 | Central device registry live for FenSense + WeldSense | Niraj | P1 | Production + Service | Open |
| 8 | Sales can visualize products on client site photos | Aakash | P1 | Sales / Marketing | Open |
| 9 | India-region remote Vigil access over cellular validated | Niraj | P1 | Solutions | Open |
| 10 | Modbus simulator ready for SI and PLC demonstrations | Krutan | P1 | Solutions / TPS | Open |
| 11 | Compliance documentation pack ready for certification path | Niraj | P0 | TPS / Compliance | Open |
| 12 | Production tracking tools ready for Q2 manufacturing batch | Krutan | P2 | Production | Open |

---

## 3. Completed Outcome — RSA / VMS Integration

> **Status: CLOSED** — Accepted in FY 26-27 Annual Plan. No Q2 execution required.

| Business Outcome | Proof of Closure |
|---|---|
| Genetec RSA integration live for Liminal-K, FenSense, and WeldSense | Annual Plan Q2 deliverable marked complete; integration usable from Vigil at customer VMS sites |
| Milestone XProtect integration live for Electric Fence, Liminal-K, FenSense, and WeldSense | Annual Plan Q2 deliverable marked complete; Vikas SPOC alignment achieved |
| Customer operators can use existing VMS workflow without replacing Security Desk / XProtect | Bidirectional alarm flow validated in approved environments |

**Management note:** Further VMS work in Q2 is limited to **defect closure only** if a live site reports a regression — not new integration scope.

---

## 4. Product Outcomes

### A. WeldSense — Field-Ready Product

**Business intent:** Solutions and Service can deploy, operate, and support WeldSense without R&D intervention.

| Outcome | Success Measure | Sign-off |
|---|---|---|
| Operator sees WeldSense as a first-class Vigil product | UI parity with FenSense/Liminal-K confirmed by TPS walkthrough | TPS |
| No duplicate or broken alerts during live operations | Zero duplicate-trigger incidents in acceptance test cycle | Niraj + TPS |
| Weld zone health visible to operators in real time | Live and historical sensor data available in properties panel; map locator returns to sensor | TPS |
| Redundant cut detection trusted for field claims | Signed physical test sheet showing 100% detection under failover | Krutan + QA |
| Formal product handover complete | 7-stage HOTO completed with written TPS acknowledgment | TPS |

---

### B. FenSense — Secure & Stable at Customer Sites

**Business intent:** Fence sites run without false alarms, security findings, or alarm clutter after recovery.

| Outcome | Success Measure | Sign-off |
|---|---|---|
| MQTT communication passes security review | VAPT checklist cleared for broker credentials and ports | Security / VAPT |
| Alarms clear automatically when sensors recover | No stuck alarms after reconnect in site replay test | TPS |
| Operators see clean, usable intrusion notifications | Multi-event UI remains readable during simultaneous alerts | TPS |
| Camera and trigger configuration trusted by installers | Validation and save flows pass Solutions configuration audit | Solutions |

---

### C. Liminal-K 3.0 — Reliable Operations

**Business intent:** Operators trust alerts, logs, and relay control at live Liminal-K deployments.

| Outcome | Success Measure | Sign-off |
|---|---|---|
| Chain cut and disconnect visible and audible | Direct-connect sensors show correct status and play audio alarm | Site operator demo |
| Relay panel usable under pressure | 6-relay grid matches physical state with no operator confusion | TPS |
| Audit-ready logging for security reviews | Unified log format with filters and export accepted by Solutions | Solutions |
| Controller stable under continuous operation | Memory stable below 70% threshold over 72-hour soak test | Krutan + QA |
| Remote access viable for India deployments | Vigil reachable over cellular SIM in approved test environment | Solutions |

---

### D. Vigil Platform — Performance & Camera

| Outcome | Success Measure | Sign-off |
|---|---|---|
| KSA client console usable under load | UI remains responsive with multiple RTSP streams active | Client SPOC |
| Sanjan camera tours run without manual intervention | Presets save, recall, and tour correctly across test cycles | Solutions |
| Sales can pitch with site visuals | Product overlay on client photo demonstrated to Sales team | Sales / Marketing |

---

## 5. Cross-Cutting Business Outcomes

| Outcome | Why it matters | Success Measure | Owner |
|---|---|---|---|
| Central device registry | One view of warranty, license, and logs across devices | FenSense + WeldSense records searchable from central service | Niraj |
| Compliance documentation pack | Unblocks UL/CE/FCC certification conversations | Architecture, wiring, and security profiles approved by TPS | Niraj |
| Modbus demonstration tool | SIs can prove PLC integration without hardware lab | Simulator demo accepted by Solutions for customer presentations | Krutan |
| Production tracking readiness | Q2 batch traceable from factory to field | Barcode + geotag flow audited for manufacturing batch | Krutan |

---

## 6. Monitoring Rhythm (Management View)

**Bi-weekly Four-Block Review** — 30 minutes, outcome language only:

| Block | Question |
|---|---|
| **Trend** | How many outcomes moved toward acceptance this fortnight? |
| **Variance** | Which outcomes are At Risk, and what business impact if delayed? |
| **Root Cause** | What dependency (TPS, hardware, certification, client) is blocking closure? |
| **Action** | What decision or resource does management need to unblock acceptance? |

**Outcome status definitions:**

| Status | Meaning |
|---|---|
| **Done** | Acceptance owner signed off; proof archived |
| **On Track** | Evidence progressing; no management action needed |
| **At Risk** | Acceptance date in doubt; dependency identified |
| **Blocked** | Cannot proceed without external decision or resource |

---

## 7. Closure Rules

An outcome is **closed** only when all three are true:

1. **Proof exists** — test sheet, sign-off email, certification result, or demo recording.
2. **Acceptance owner confirms** — TPS, Solutions, Sales, VAPT, or named client SPOC.
3. **Handover complete** — where applicable, formal HOTO stage acknowledged.

Engineering activity alone does **not** close an outcome.

---

## 8. Team Accountability (Outcome Ownership)

| Member | Primary Outcome Areas |
|---|---|
| **Niraj Rana** | Security compliance, triggers integrity, central registry, IoT access, documentation & HOTO |
| **Krutan Lakeshri** | Liminal-K stability, logging, Modbus tool, physical validation, production tracking |
| **Aakash Sharma** | WeldSense parity, FenSense alarm UX, camera/performance, sales visualization |

---

## 9. Alignment with FY 26-27 Annual Plan

| Annual Plan Theme | Q2 Software Outcome |
|---|---|
| WeldSense handover to Solutions | Outcome #2 — 7-stage HOTO + TPS sign-off |
| FenSense / WeldSense VAPT | Outcome #3 — MQTT security acceptance |
| Vigil IoT SIM (India) | Outcome #9 — cellular remote access proof |
| Modbus simulator | Outcome #10 — SI demonstration readiness |
| Central database | Outcome #7 — warranty/license/log consolidation |
| Product visualization for Sales | Outcome #8 — site image overlay tool |
| Genetec + Milestone integration | **Completed** — no Q2 scope |

---

*Internal engineering tracking (Taiga issues, epics) supports these outcomes but is not the management reporting layer.*
