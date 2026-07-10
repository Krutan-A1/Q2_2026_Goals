# Q2 2026 RSA Integration Key Result Areas (KRAs) & Tasks

This document details the Key Result Areas (KRAs) and specific mapped tasks for the **RSA Integration** project during Q2 2026. The goals focus on integrating and certifying Vigil with Genetec WebSDK and Milestone XProtect systems for Liminal-K, FenSense, and WeldSense.

---

## 1. Genetec WebSDK VMS Integration & Certification Prep [P0]

* **Owner:** `@Aakash`  
* **Duration:** 12 Days (Beta: O=8, M=11, P=20)  
* **Description:** Build a secure Genetec integration using the WebSDK to map and trigger alarms for Liminal-K, FenSense, and WeldSense. Develop authentication, session recovery, and event synchronization for operator control on the Genetec Security Desk.

### SMART KRA Definition

| Dimension | Genetec WebSDK VMS Integration KRA |
| :--- | :--- |
| **Specific** | Build a secure connection to Genetec Security Center via WebSDK to trigger, update, and sync alarms/events from Liminal-K, FenSense, and WeldSense. |
| **Measurable** | 100% of product alarm events successfully trigger in Genetec Security Desk; bidirectional acknowledge/reset sync verified with logs. |
| **Achievable** | Build on the existing Vigil VMS manager layer, using Genetec WebSDK API guidelines and event-mapping schemas. |
| **Relevant** | Enables integration with client-site Genetec Security Center VMS environments, preserving their existing security operational workflows. |
| **Time-Bound** | Complete connection flows, per-product alarm mapping, and verification testing within 12 days. |

### Mapped Tasks
- [ ] **WebSDK Connection & Authentication Setup**  
  * **Summary:** Implement secure token retrieval, session management, and keep-alive checks to maintain active connections with Genetec Security Center.
- [ ] **Liminal-K Event Mapping to Genetec**  
  * **Summary:** Map Kore alarms, sensor intrusion, relay board critical states, and zone events to Genetec alarm entities.
- [ ] **FenSense Event Mapping to Genetec**  
  * **Summary:** Map fence intrusion and cut detection events to trigger mapped Genetec alarms.
- [ ] **WeldSense Event Mapping to Genetec**  
  * **Summary:** Map per-wire cuts and intrusion threshold breaches to specific Genetec alarm identifiers.
- [ ] **Acknowledge and Reset Synchronization**  
  * **Summary:** Develop bidirectional synchronization logic to ensure that clearing or acknowledging alarms in Genetec updates Vigil and vice-versa.
- [ ] **VAPT Compliance & Logging Audits**  
  * **Summary:** Verify that all WebSDK tokens/credentials are secured server-side and log all API transactions cleanly for auditing.

---

## 2. Milestone XProtect Integration & Certification Prep [P0]

* **Owner:** `@Krutan`  
* **Duration:** 14 Days (Beta: O=10, M=13, P=22)  
* **Description:** Update the Milestone XProtect SDK client integration using the C++ wrapper to map Kore alarms, fence cuts, and WeldSense events. Ensure compatibility with the Milestone 2025/26 releases and complete the official SDK certification checklist.

### SMART KRA Definition

| Dimension | Milestone XProtect Integration KRA |
| :--- | :--- |
| **Specific** | Update and harden the Milestone XProtect client integration using the C++ SDK wrapper to sync alarms across all three product lines. |
| **Measurable** | Pass all checks in the official XProtect Client SDK certification checklist and resolve all performance/sluggishness issues. |
| **Achievable** | Build on top of the existing Milestone SDK configuration wrapper, addressing connection drops and script compatibility issues. |
| **Relevant** | Crucial for high-security enterprise sites using Milestone VMS systems for active perimeter monitoring. |
| **Time-Bound** | Implement SDK updates, complete verification testing, and obtain certification prep sign-off within 14 days. |

### Mapped Tasks
- [ ] **#361: Milestone service not functioning with updated script on newer version**  
  * **Summary:** Fix service startup issues and script incompatibilities on newer Milestone installations.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#283: Updating Milestone integration on internal product website**  
  * **Summary:** Document and publish the latest Milestone integration capabilities and setup guides on the internal product portal.  
  * **Status:** New | **Assignee:** Krishna Patel
- [ ] **Milestone SDK C++ Wrapper Stabilization**  
  * **Summary:** Troubleshoot and fix SDK wrapper memory management issues to ensure continuous service uptime.
- [ ] **Liminal-K / FenSense / WeldSense Alarm Mapping**  
  * **Summary:** Connect and map specific device event payloads (Kore alerts, fence cuts, wire threshold breaches) to Milestone alarm entities.
- [ ] **VMS Connection Recovery Logic**  
  * **Summary:** Deploy robust client reconnect features to automatically re-establish communication with the XProtect Server after network dropouts.
- [ ] **XProtect Certification Checklist Verification**  
  * **Summary:** Execute and verify all checks in the Milestone SDK certification test checklist to ensure compliance.
