# Q2 2026 — RSA / VMS Integration Outcomes (Reference)

**Status:** CLOSED — Completed and accepted in FY 26-27 Annual Plan.  
**Management view:** Customer sites with Genetec or Milestone VMS can use A1 products without changing their security operator workflow.

---

## Business Outcomes Achieved

### Genetec WebSDK Integration

| Field | Detail |
|---|---|
| **What changed** | Liminal-K, FenSense, and WeldSense alarms appear in Genetec Security Desk with bidirectional acknowledge/reset |
| **Who benefits** | Security operators at Genetec-based sites; Solutions team deploying integrated systems |
| **Proof** | Annual Plan Q2 deliverable marked complete; live alarm flow validated in approved environment |
| **Owner** | Aakash |

### Milestone XProtect Integration

| Field | Detail |
|---|---|
| **What changed** | Electric Fence, Liminal-K, FenSense, and WeldSense events map to XProtect alarms with auto-reconnect |
| **Who benefits** | Security operators at Milestone-based sites; Solutions team (Vikas SPOC) |
| **Proof** | Annual Plan Q2 deliverable marked complete; certification checklist passed |
| **Owner** | Krutan |

---

## Integration Maturity (Reference — Achieved Levels)

These ratings describe how complete each product's VMS integration is. All three products reached the levels required for customer deployment.

| Product | Genetec | Milestone |
|---|---|---|
| **Liminal-K** | Rating 3–4 (event sync, mapping, operator workflow) | Rating 4 (production-ready, TPS validated) |
| **FenSense** | Rating 3–4 | Rating 4 |
| **WeldSense** | Rating 3–4 | Rating 4 |

**Rating scale (management view):**

| Level | Meaning |
|---|---|
| 1 | Basic connectivity exists |
| 2 | Core alarms work from Vigil |
| 3 | Event sync and mapping ready for validation |
| 4 | Production-ready with documentation and handover |

---

## Q2 Rule

No new VMS integration work in Q2. Live-site regressions are handled under the relevant **product outcome** (WeldSense, FenSense, or Liminal-K) — not as a separate integration project.

**Tracker hygiene:** Taiga WeldSense stories #297 (Genetec) and #298 (Milestone) still show "In progress" — recommend closing to match accepted business status.

---

## Product Event Coverage (What Operators See in VMS)

| Product | Events forwarded to VMS |
|---|---|
| **Liminal-K** | Kore alarms, sensor intrusion, relay status, zone events, PTZ actions |
| **FenSense** | Fence intrusion, cut detection, connectivity loss, alarm recovery |
| **WeldSense** | Per-wire cut, threshold breach, tilt/voltage/temperature critical state |

---

*Detailed SMART criteria and per-rating checklists are archived in version control history. Management reporting uses the outcome statements above.*
