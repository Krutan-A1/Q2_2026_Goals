# Q2 2026 RSA Integration Key Result Areas (KRAs) & Tasks

This document outlines the Key Result Areas (KRAs) and detailed task breakdowns for the **RSA Integration** project in Q2 2026. The focus is entirely on outcomes and deliverables rather than the engineering effort.

---

## 1. Genetec WebSDK VMS Integration & Certification Prep [P0]

* **Owner:** `@Aakash`  
* **Duration:** 12 Days  
* **Outcome-Oriented KRA:** Deliver a certified Genetec Security Center WebSDK integration for Liminal-K, FenSense, and WeldSense, supporting bidirectional alarm syncing, authentication, and live streaming on Genetec Security Desk.

### Mapped Tasks (Detailed Explanations)

*   **[ ] Establish Secure WebSDK Connection & Authentication**  
    *   *Explanation:* The integration requires secure token retrieval and session management. This task involves writing token generation, keep-alive routines, and session recovery scripts to maintain active communication with the Genetec WebSDK service.
*   **[ ] Map Liminal-K Events to Genetec Alarms**  
    *   *Explanation:* Kore alerts, sensor intrusion, and relay board statuses must trigger alarms in Genetec. The developer must write event mappings to link Liminal-K events to Genetec alarm entities.
*   **[ ] Map FenSense Events to Genetec Alarms**  
    *   *Explanation:* Fence intrusion and cut events must notify Genetec operators immediately. This task requires mapping FenSense event payloads to Genetec alarm triggers over WebSDK.
*   **[ ] Map WeldSense Events to Genetec Alarms**  
    *   *Explanation:* Per-wire cuts and resistance threshold breaches must be identifiable in Genetec. The developer must map WeldSense wire-cut events to specific Genetec alarm identifiers.
*   **[ ] Bidirectional Acknowledge/Reset Synchronization**  
    *   *Explanation:* When an operator clears an alarm in Genetec Security Desk, the state must sync back to Vigil, and vice versa. This task requires writing sync hooks to handle status updates in real-time.
*   **[ ] Audit WebSDK Logging and Token Security**  
    *   *Explanation:* Secure credential handling is required to pass VAPT certification. The developer must secure all WebSDK tokens server-side and log all API transactions cleanly for auditing.

---

## 2. Milestone XProtect Integration & Certification Prep [P0]

* **Owner:** `@Krutan`  
* **Duration:** 14 Days  
* **Outcome-Oriented KRA:** Deliver a certified Milestone XProtect integration package utilizing the C++ SDK wrapper that supports stable event streaming, alarm mapping, and automatic connection recovery.

### Mapped Tasks (Detailed Explanations)

*   **[ ] #361: Fix Milestone Service Startup on Newer Versions**  
    *   *Explanation:* The Milestone service fails to start on newer client installations due to script incompatibility with updated client software. This task requires rewriting the service manager integration scripts to match modern Milestone SDK classes.
*   **[ ] #283: Update Integration Documentation on Product Website**  
    *   *Explanation:* SIs lack clear instructions on how to configure and deploy the Milestone integration. This task involves updating the internal portal with step-by-step guides, troubleshooting procedures, and screenshots.
*   **[ ] Stabilize Milestone SDK C++ Wrapper Memory Management**  
    *   *Explanation:* Memory leaks in the C++ wrapper cause the service to crash during long periods of activity. The developer must profile memory allocation, fix pointer leaks, and compile the updated wrapper binaries.
*   **[ ] Map Liminal-K / FenSense / WeldSense Events to Milestone Alarms**  
    *   *Explanation:* Sensor events must map to Milestone alarm definitions. This task requires configuring the Milestone VMS manager to map event triggers across all three product lines.
*   **[ ] Implement Auto-Reconnect Logic for VMS Connection**  
    *   *Explanation:* Network drops leave the integration in a disconnected state, requiring manual restarts. This task requires implementing client-side reconnect routines that automatically re-establish communication when networks recover.
*   **[ ] Validate Milestone Certification Test Checklist**  
    *   *Explanation:* The integration must pass all criteria in the Milestone SDK checklist before customer release. The developer must run all test cycles on the checklist and document the results.
