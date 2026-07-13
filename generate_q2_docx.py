"""Generate Q2 2026 Software Team KRA Plan as DOCX."""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUTPUT = r"D:\Niraj\Progamming\A1\Q2_2026_Goals\q2_kra_plan.docx"


def set_cell_shading(cell, fill_hex):
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill_hex)
    shading.set(qn("w:val"), "clear")
    cell._tc.get_or_add_tcPr().append(shading)


def add_table(doc, headers, rows, header_fill="1F4E79"):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        set_cell_shading(hdr[i], header_fill)
        for p in hdr[i].paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)
                r.font.size = Pt(9)
    for ri, row in enumerate(rows):
        cells = table.rows[ri + 1].cells
        for ci, val in enumerate(row):
            cells[ci].text = str(val)
            for p in cells[ci].paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9)
    return table


def add_goal(doc, label, title, status, priority, meta, tasks):
    h = doc.add_heading(f"{label}: {title}", level=2)
    p = doc.add_paragraph()
    parts = [status]
    if priority:
        parts.insert(0, priority)
    run = p.add_run(" · ".join(parts))
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(80, 80, 80)

    mp = doc.add_paragraph(meta)
    mp.style = "List Bullet"
    for key in ("Success", "Proof", "Owner", "Sign-off"):
        if key + ":" in meta:
            pass

    doc.add_paragraph("Tasks:", style="Heading 3")
    for kind, text in tasks:
        prefix = "◆ " if kind == "outcome" else "▸ "
        tp = doc.add_paragraph(prefix + text, style="List Bullet")
        if kind == "outcome":
            for r in tp.runs:
                r.font.color.rgb = RGBColor(0, 100, 0)
        else:
            for r in tp.runs:
                r.font.color.rgb = RGBColor(100, 100, 100)
    doc.add_paragraph()


def add_kra(doc, num, title, status, description, goals, note=None):
    doc.add_heading(f"KRA {num}: {title}", level=1)
    p = doc.add_paragraph()
    r = p.add_run(f"Status: {status}")
    r.bold = True
    doc.add_paragraph(description)
    for g in goals:
        add_goal(doc, *g)
    if note:
        np = doc.add_paragraph(note)
        np.paragraph_format.left_indent = Inches(0.25)
        for r in np.runs:
            r.italic = True


def build():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Title
    t = doc.add_heading("Q2 2026 — Software Team KRA Plan", 0)
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = doc.add_paragraph(
        "Three-level structure: KRA (commitment) → Goals (outcomes) → Tasks (proof steps)"
    )
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta.add_run(
        "Team: Niraj Rana · Krutan Lakeshri · Aakash Sharma\n"
        "Quarter: Apr – Jun 2026 · Updated: July 12, 2026"
    )
    doc.add_paragraph(
        "Scope lock: Stabilization, security remediation, handover, and field readiness only. "
        "Solutions, Service, and Sales operate without R&D dependency by quarter end."
    )
    doc.add_page_break()

    # Structure
    doc.add_heading("Document Structure", level=1)
    doc.add_heading("1. KRA — Key Result Area", level=2)
    doc.add_paragraph(
        "Main title. One business commitment per product or platform theme. "
        "Description states the outcome the organization gets — not what engineers will build."
    )
    doc.add_heading("2. Goals — Outcome Based", level=2)
    doc.add_paragraph(
        "Each KRA breaks into 2–7 goals. Every goal has a success measure, proof of closure, "
        "owner, and acceptance sign-off authority (TPS, Solutions, VAPT, client SPOC)."
    )
    doc.add_heading("3. Tasks — Proof Steps", level=2)
    doc.add_paragraph(
        "◆ Outcome tasks — acceptance criteria phrased as business result.\n"
        "▸ Effort tasks — implementation or tracker items supporting the goal."
    )
    doc.add_paragraph("Closure rule — all three required:")
    for item in [
        "Proof document exists (test sheet, sign-off, VAPT note)",
        "Acceptance owner confirms",
        "HOTO complete where applicable (7-stage + TPS acknowledgment)",
    ]:
        doc.add_paragraph(item, style="List Bullet")
    doc.add_page_break()

    # Dashboard
    doc.add_heading("KRA Summary — Goals Roll-Up", level=1)
    add_table(
        doc,
        ["KRA", "Description (Outcome)", "Goals", "Owner(s)", "Sign-off", "Status"],
        [
            ("KRA 1 RSA / VMS", "Customer VMS workflows unchanged; A1 alarms in Genetec & Milestone", "2", "Aakash, Krutan", "TPS (Viraj/Vikas)", "Closed"),
            ("KRA 2 WeldSense", "Solutions & Service own WeldSense deployments end-to-end", "6", "Aakash, Niraj, Krutan", "TPS, QA, Solutions", "Blocked"),
            ("KRA 3 FenSense", "Fence sites secure; alarms recover correctly; installers trust config", "6", "Niraj, Aakash", "VAPT, TPS, Solutions", "Open"),
            ("KRA 4 Liminal-K 3.0", "Trustworthy alerts, usable controls, audit logs, stable controllers", "7", "Aakash, Krutan, Niraj", "TPS, Solutions, QA", "Open"),
            ("KRA 5 Client Experience", "KSA, Sanjan, and Sales client-facing experiences work reliably", "3", "Aakash", "Client SPOC, Solutions, Sales", "Open"),
            ("KRA 6 Platform", "Registry, compliance, production traceability for Q2 batch", "3", "Niraj, Krutan", "Service, Compliance, Production", "Open"),
        ],
    )
    doc.add_paragraph(
        "Summary: 6 KRAs · 27 Goals · 1 KRA Closed · 4 Goals Partial · 2 Goals Blocked · 20 Goals Open"
    )
    doc.add_page_break()

    # Current state
    doc.add_heading("Current State (July 2026)", level=1)
    doc.add_heading("Nearest Goal Closures", level=2)
    for item in [
        "FenSense Goal D — Installer config: 11 items Ready for Test",
        "WeldSense Goal D — Redundant proof: physical test #202 Ready for Test",
        "WeldSense Goal F — Simulator Epic #204 core dev Done",
        "KRA 1 — Done per Annual Plan (Taiga #297/#298 need cleanup)",
    ]:
        doc.add_paragraph(item, style="List Bullet")
    doc.add_heading("Blockers Needing Management", level=2)
    for item in [
        "WeldSense Goal E — HOTO training #197 Needs Info",
        "FenSense Goal E — Kakinada telemetry #426 Needs Info",
        "Liminal-K Goal E — Sanjan IoT SIM field test pending",
        "WeldSense Goal D — Shielded connectors #200 Needs Info",
    ]:
        doc.add_paragraph(item, style="List Bullet")
    doc.add_paragraph(
        "Capacity: Aakash owns 14+ goals across KRAs 2–5. Confirm priority order so P0 closures are not spread thin."
    )
    doc.add_page_break()

    # KRA 1
    add_kra(
        doc, 1, "RSA / VMS Integration", "Closed",
        "Customer sites keep existing Genetec and Milestone operator workflows while "
        "Liminal-K, FenSense, and WeldSense feed alarms into the security console.",
        [
            ("Goal 1", "Genetec RSA Integration Accepted", "Done", "",
             "Success: Operator views, acknowledges, clears A1 alarms from Security Desk; bidirectional sync. "
             "Proof: Annual Plan Q2 complete. Owner: Aakash. Sign-off: Viraj SPOC (TPS)",
             [("outcome", "Liminal-K, FenSense, WeldSense alarms usable from Genetec Security Desk"),
              ("outcome", "Kore alarms, intrusion, relay status, zone events, PTZ actions forwarded per product"),
              ("effort", "Close Taiga #297 tracker hygiene — still In Progress")]),
            ("Goal 2", "Milestone XProtect Integration Accepted", "Done", "",
             "Success: Mapped alarms; auto-reconnect after network drop. "
             "Proof: Annual Plan Q2 complete; certification checklist. Owner: Krutan. Sign-off: Vikas SPOC",
             [("outcome", "Electric Fence, Liminal-K, FenSense, WeldSense trigger XProtect alarms without manual restart"),
              ("outcome", "Fence intrusion, cut detection, per-wire cut, threshold events visible to operators"),
              ("effort", "Close Taiga #298 tracker hygiene — still In Progress")]),
        ],
        "Q2 rule: VMS work is regression-only under the relevant product KRA.",
    )
    doc.add_page_break()

    # KRA 2
    add_kra(
        doc, 2, "WeldSense Field-Ready Product", "Blocked",
        "Solutions and Service deploy, operate, and support WeldSense without calling R&D "
        "for every site issue. HOTO (Goal E) is the quarter-critical closure gate.",
        [
            ("Goal A", "Complete Vigil Product Experience", "Open", "P0",
             "Success: TPS parity walkthrough — icon, arm zones, notifications, IP config. "
             "Proof: Signed parity checklist. Owner: Aakash. Sign-off: TPS",
             [("outcome", "Operators treat WeldSense equal to FenSense/Liminal-K — rotatable icon, arm/disarm zones"),
              ("outcome", "Installers configure WeldSense on correct network subnet without workarounds"),
              ("effort", "Default IP wrong subnet (#385) — New"),
              ("effort", "Arm Zone missing in UI (#382) — New"),
              ("effort", "Log labels show LiminalKManager (#381) — New")]),
            ("Goal B", "Zero Duplicate or Broken Alerts", "Open", "P0",
             "Success: Duplicate blocked; 10-sensor test zero duplicates; trigger actions fire. "
             "Proof: TPS + Solutions test log. Owner: Niraj",
             [("outcome", "Installers configure triggers once; operators never see double alarms"),
              ("outcome", "PTZ and relay trigger actions fire correctly on intrusion"),
              ("effort", "Duplicate config not blocked (#391, #388) — New"),
              ("effort", "Broken trigger action (#390) — New"),
              ("effort", "Copy trigger shortcut (#389) — New")]),
            ("Goal C", "Operator Self-Service Diagnostics", "Open", "P1",
             "Success: Live KP gauges; historical graphs; map returns to sensor. "
             "Proof: TPS operator walkthrough. Owner: Aakash",
             [("outcome", "Operators read live weld-zone KP values and historical thresholds without R&D"),
              ("outcome", "Closing detail view returns map to sensor location with highlight"),
              ("effort", "Live KP in properties (#387) — New"),
              ("effort", "Historical graph (#383), export (#384) — New"),
              ("effort", "Map locator (#349) — In Progress")]),
            ("Goal D", "Redundant Cut Detection Proof", "Partial", "P0",
             "Success: 100% detection on physical wire-cut failover. "
             "Proof: Signed physical test sheet. Owner: Krutan. Sign-off: QA + TPS",
             [("outcome", "Sales and Solutions claim redundant failover with documented evidence"),
              ("outcome", "Office redundant hardware setup produces signed acceptance test log"),
              ("effort", "Physical cut test (#202) — Ready for Test"),
              ("effort", "Hardware kit (#199) — Ready for Test"),
              ("effort", "Scanning conflict (#386) — New; Connectors (#200) — Needs Info")]),
            ("Goal E", "Formal Handover to Solutions (7-Stage HOTO)", "Blocked", "P0",
             "Success: Testing → Docs → Tutorials → Training → Assessment → Handover → TPS Acknowledgment. "
             "Proof: Written TPS sign-off. Owner: Niraj",
             [("outcome", "Solutions and Service own WeldSense deployments end-to-end"),
              ("outcome", "TPS provides written acknowledgment that handover is complete"),
              ("effort", "Team training on codebase (#197) — Needs Info — MANAGEMENT BLOCKER")]),
            ("Goal F", "Customer Demo Simulator (Epic #204)", "Partial", "P1",
             "Success: Simulator passes acceptance; training delivered; demo archived. "
             "Proof: Demo recording + Solutions acknowledgment. Owner: Aakash",
             [("outcome", "Sales/Solutions demo redundant and non-redundant behavior without full hardware kit"),
              ("effort", "Epic #204: Architecture, redundant/non-redundant dev, docs — Done"),
              ("effort", "Additional features, training — In Progress; Testing — New")]),
        ],
    )
    doc.add_page_break()

    # KRA 3
    add_kra(
        doc, 3, "FenSense Secure & Stable at Customer Sites", "Open",
        "Customer fence sites run without security findings, false alarm clutter, or broken installer workflows. "
        "Taiga: 236 issues, 130 closed.",
        [
            ("Goal A", "VAPT Security Clearance", "Open", "P0",
             "Success: Unique broker credentials; non-default ports; no anonymous MQTT. "
             "Proof: VAPT clearance note. Owner: Niraj",
             [("outcome", "FenSense deployments pass security audit with no open MQTT broker findings"),
              ("effort", "Mosquitto auth (#524), custom ports (#522), login UI (#518) — New")]),
            ("Goal B", "Alarms Clear After Sensor Recovery", "Open", "P0",
             "Success: Reconnect test — alarms auto-clear; no queue drops. Owner: Aakash",
             [("outcome", "Operators not left with screaming alarms after sensor reconnects"),
              ("outcome", "MQTT queue retains events during long sessions"),
              ("effort", "Stale alarm (#516), offline stuck (#515), queue drops (#523), popup (#496) — New")]),
            ("Goal C", "Usable UI During Live Intrusions", "Open", "P0",
             "Success: Multi-intrusion test — notifications stack cleanly; FencePCB on map. Owner: Aakash",
             [("outcome", "Security operators act during simultaneous multi-sensor events without UI blocking"),
              ("effort", "Graph layout (#517), missing FencePCB icon (#525) — New")]),
            ("Goal D", "Installer Configuration Trusted", "Near Closure", "P1",
             "Success: Camera validation, trigger CRUD, live visualizer pass Solutions audit. Owner: Niraj + Aakash",
             [("outcome", "Solutions engineers configure cameras and triggers without page refresh or empty saves"),
              ("effort", "11 Ready for Test — cameras (#205–#209, #214, #337) + triggers (#212, #216–#218)")]),
            ("Goal E", "Kakinada Telemetry Reliability", "Blocked", "P1",
             "Success: 72hr soak — no zero-value freeze. Owner: Aakash. Sign-off: Site SPOC",
             [("outcome", "Kakinada site does not require reboots to restore sensor readings"),
              ("effort", "Telemetry freeze (#426) — Needs Info — site SPOC input required")]),
            ("Goal F", "Central Device Visibility (shared KRA 6)", "Open", "P1",
             "Success: Service queries warranty, license, logs for FenSense fleet. Owner: Niraj",
             [("outcome", "Service team tracks any FenSense device from one central registry"),
              ("effort", "Extend Liminal-K Q1 registry schema to FenSense — Q2 Annual Plan target")]),
        ],
    )
    doc.add_page_break()

    # KRA 4
    add_kra(
        doc, 4, "Liminal-K 3.0 Reliable Operations", "Open",
        "Live Liminal-K sites have trustworthy alerts, usable relay controls, audit-ready logs, "
        "and controllers stable for 72+ hours. 189 Taiga issues, 111 closed.",
        [
            ("Goal A", "Trustworthy Chain Cut & Disconnect Alerts", "Open", "P0",
             "Success: Disconnect icon + audio; no false cuts; MQTT heartbeat matches. Owner: Aakash",
             [("outcome", "Security staff see AND hear alerts when direct-connect Kore link drops"),
              ("outcome", "No false chain-cut alarms during stable operation"),
              ("effort", "Missing icon (#404), no audio (#403), false cut (#386), false controller down (#388) — New")]),
            ("Goal B", "Relay Panel Usable Under Pressure", "Open", "P1",
             "Success: 6-relay grid matches physical state; toggle waits for MQTT ack. Owner: Aakash",
             [("outcome", "Operators toggle 6 relays confidently with real-time state match"),
              ("effort", "6-relay UI redesign (#402) — New")]),
            ("Goal C", "Audit-Ready Logging", "Open", "P1",
             "Success: ISO-8601 timestamps; filters; CSV/XLSX export. Owner: Krutan",
             [("outcome", "Solutions and auditors export, filter, and trust log data for compliance"),
              ("effort", "8 logging items (#405–#410, #284, #389) — New")]),
            ("Goal D", "Controller Stable for 72+ Hours", "Open", "P0",
             "Success: Memory <70%; automated log pruning; clock sync. Owner: Krutan",
             [("outcome", "No controller hangs or forced reboots due to log database growth"),
              ("effort", "Clock/date sync (#349) — New (hardware backup battery dependency)")]),
            ("Goal E", "India Cellular Remote Access", "Open", "P1",
             "Success: Remote Vigil over IoT SIM with secure VPN tunnel. Owner: Niraj",
             [("outcome", "Solutions access Vigil at cellular-only India sites without on-site IT"),
              ("effort", "M2M dev complete per Annual Plan; Sanjan field test (#108) — New")]),
            ("Goal F", "Modbus Demonstration Tool for SI Partners", "Open", "P1",
             "Success: Simulator demo accepted for customer PLC presentations. Owner: Krutan",
             [("outcome", "SIs prove PLC integration without shipping hardware to every meeting"),
              ("outcome", "Standalone UI simulates LK, WeldSense, FenSense Modbus registers over RS485"),
              ("effort", "Build Modbus simulator — Annual Plan Q2; post-production ID (#126) — New")]),
            ("Goal G", "Camera Presets Reliable at Sanjan", "Open", "P1",
             "Success: Preset save/recall + tour sweep verification log. Owner: Aakash",
             [("outcome", "Sanjan operators run automated camera sweeps without manual repositioning"),
              ("effort", "Preset/tour implementation (#395) — New")]),
        ],
        "Epic #353 (Firmware Tilt Alarm) tracked separately under hardware roadmap unless escalated to P0.",
    )
    doc.add_page_break()

    # KRA 5
    add_kra(
        doc, 5, "Client-Facing Experience", "Open",
        "KSA retention, Sanjan site operations, and Sales revenue enablement — client-visible results.",
        [
            ("Goal A", "Sanjan Camera Tours Run Without Manual Intervention", "Open", "P1",
             "Success: Presets persist; tour completes multiple cycles without drift. Owner: Aakash",
             [("outcome", "Sanjan operators rely on automated sweeps — no manual repositioning after preset save"),
              ("effort", "Linked to Liminal-K Goal G (#395) — shared delivery path")]),
            ("Goal B", "KSA Client Console Usable Under Multi-Stream Load", "Open", "P1",
             "Success: Console responsive with multiple RTSP feeds. Owner: Aakash. Sign-off: Ahmed",
             [("outcome", "Ahmed operates Vigil with multiple live feeds without frozen or sluggish UI"),
              ("outcome", "No manual refresh needed during live security events"),
              ("effort", "Performance investigation from KSA lag reports (#330)")]),
            ("Goal C", "Sales Site Visualization Tool", "Open", "P1",
             "Success: Upload photo → overlay product PNG → present in client meeting. Owner: Aakash",
             [("outcome", "Sales shows clients how fences, gates, sensors look on their actual site photo"),
              ("outcome", "Improves close rate and reduces miscommunication in proposals"),
              ("effort", "Build overlay tool — Annual Plan Q2 superimposition deliverable")]),
        ],
    )
    doc.add_page_break()

    # KRA 6
    add_kra(
        doc, 6, "Platform, Compliance & Production", "Open",
        "Cross-product infrastructure for Service operations, certification, and Q2 manufacturing traceability.",
        [
            ("Goal A", "Central Device Registry (FenSense + WeldSense)", "Open", "P1",
             "Success: Query warranty, license, expiry, logs from one service. Owner: Niraj",
             [("outcome", "Service team stops losing hours tracking devices individually across the fleet"),
              ("effort", "Liminal-K registry started Q1; FenSense + WeldSense extension — Q2 target")]),
            ("Goal B", "UL/CE/FCC Compliance Documentation Pack", "Open", "P0",
             "Success: Architecture guide, wiring diagrams, security profiles approved. Owner: Niraj",
             [("outcome", "Certification and export market conversations unblocked for WS, LK, Configurator"),
              ("effort", "Draft and submit documentation pack for TPS/Compliance review")]),
            ("Goal C", "Q2 Manufacturing Batch Tracking", "Open", "P2",
             "Success: Barcode + geotag flow audited for Q2 batch. Owner: Krutan",
             [("outcome", "Production traceability from factory floor to field deployment for Q2 batch"),
              ("effort", "Audit and operationalize barcode scanning + geotagging workflow")]),
        ],
    )
    doc.add_page_break()

    # Accountability
    doc.add_heading("Goal Ownership by Team Member", level=1)
    add_table(
        doc,
        ["Member", "KRAs", "Goals Owned", "Key Sign-offs", "Blockers"],
        [
            ("Niraj Rana", "KRA 2, 3, 4, 6", "10 goals", "VAPT, TPS (HOTO), Service, Compliance", "Training #197 blocks WeldSense HOTO"),
            ("Krutan Lakeshri", "KRA 1, 2, 4, 6", "6 goals", "QA + TPS, Solutions, Production", "Hardware procurement for redundant test"),
            ("Aakash Sharma", "KRA 1–5", "14 goals", "TPS, Ahmed, Solutions, Sales", "High goal count — prioritization needed"),
        ],
    )
    doc.add_paragraph(
        "Management ask: Confirm Aakash's P0 priority order across KRAs 2, 3, 4, and 5 before mid-quarter."
    )
    doc.add_page_break()

    # Review
    doc.add_heading("Bi-Weekly Management Review (30 min)", level=1)
    for title, text in [
        ("1. Trend", "How many goals moved toward acceptance per KRA?"),
        ("2. Variance", "Which KRAs are At Risk? Impact if WeldSense HOTO or FenSense VAPT slips?"),
        ("3. Root Cause", "What external dependency blocks goal closure?"),
        ("4. Action", "What decision does management make this fortnight?"),
    ]:
        doc.add_heading(title, level=2)
        doc.add_paragraph(text)
    add_table(
        doc,
        ["Status", "Definition (Goal level)", "Management Action"],
        [
            ("Done", "Acceptance owner signed off; proof archived", "None — KRA rolls up when all goals done"),
            ("On Track", "Outcome tasks progressing toward sign-off", "Monitor only"),
            ("At Risk", "Acceptance date in doubt", "Discuss mitigation"),
            ("Blocked", "Cannot proceed without external decision", "Unblock this fortnight"),
        ],
    )
    doc.add_page_break()

    # Annual Plan
    doc.add_heading("FY 26-27 Annual Plan → KRA Mapping", level=1)
    add_table(
        doc,
        ["Annual Plan Item", "KRA / Goal", "Plan Q2", "Software Q2", "Gap"],
        [
            ("Genetec + Milestone integration", "KRA 1 · Goals 1–2", "Complete", "Closed", "Taiga cleanup only"),
            ("WeldSense handover to Solutions", "KRA 2 · Goal E", "Incomplete", "Blocked", "Training #197"),
            ("Vigil IoT SIM (India)", "KRA 4 · Goal E", "M2M dev done", "Open", "Sanjan field test"),
            ("Modbus simulator", "KRA 4 · Goal F", "Q2 deliverable", "Open", "Build + Solutions demo"),
            ("Central database", "KRA 6 · Goal A", "FS+WS in Q2", "Open", "Schema + sync"),
            ("Product visualization (Sales)", "KRA 5 · Goal C", "Q2 deliverable", "Open", "Build + Sales demo"),
            ("Multilingual UI", "—", "Complete", "Carry-over", "Not Q2 scope"),
        ],
    )

    doc.save(OUTPUT)
    print(f"Created: {OUTPUT}")


if __name__ == "__main__":
    build()
