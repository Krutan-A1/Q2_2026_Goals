# Q2 2026 WeldSense Key Result Areas (KRAs) & Tasks

This document details the Key Result Areas (KRAs) and specific mapped tasks for the **WeldSense** project during Q2 2026. The goals focus on stabilizing Q1 releases, fixing regressions, resolving UI/UX issues, redundant setup physical testing, and completing a 7-stage team handover.

---

## 1. WeldSense Code Stabilization & UI Feature Parity [P0]

* **Owner:** `@Aakash`  
* **Duration:** 10 Days (Beta: O=7, M=10, P=13)  
* **Description:** Refactor and stabilize WeldSense UI/Configurator code to match features present in FenSense and Liminal-K. Add features like rotatable icons, audio alarms, default IP routing, and arm zone controls to Vigil.

### SMART KRA Definition

| Dimension | WeldSense Code Stabilization & UI Feature Parity KRA |
| :--- | :--- |
| **Specific** | Build WeldSense visual controls, icons, alarm routing, and default configurations in the Vigil UI to match the Liminal-K and FenSense feature parity requirements. |
| **Measurable** | Implement functional rotatable sensor icons, custom default IP configuration templates, and alarm zone controls, verified via testing UI views and configuration logs. |
| **Achievable** | Build on the existing Vigil UI codebase and reuse the front-end layout structures currently working for FenSense/Liminal-K. |
| **Relevant** | Brings WeldSense to feature parity with other ESS products, resolving inconsistent customer experiences and alignment bugs. |
| **Time-Bound** | Complete implementation, developer self-testing, and UI styling reviews within 10 days of starting. |

### Mapped Tasks (Taiga Issues)
- [ ] **#385: Default IP Address Issue**  
  * **Summary:** IP addresses are defaulting to 192.169.x.x instead of 192.168.x.x, breaking standard VIGIL integration routing.  
  * **Status:** New | **Assignee:** Unassigned
- [ ] **#382: Feature Request: Add Arm Zone in Vigil UI**  
  * **Summary:** Provide a front-end option to Arm/Disarm zones specifically for WeldSense setups.  
  * **Status:** New | **Assignee:** Unassigned
- [ ] **#381: Remove Liminal-K residues from WeldSense logs**  
  * **Summary:** The message 'LiminalKManager' was observed on the WeldSense Logs page due to overlapping configurations.  
  * **Status:** New | **Assignee:** `@Niraj`

---

## 2. Triggers Bug Remediation & Duplicate Prevention [P0]

* **Owner:** `@Niraj`  
* **Duration:** 5 Days (Beta: O=3, M=5, P=7)  
* **Description:** Troubleshoot and remediate bugs in the trigger actions that cause double event firing. Implement code-level verification logic to validate and reject duplicate triggers configured for the same sensor.

### SMART KRA Definition

| Dimension | Triggers Bug Remediation & Duplicate Prevention KRA |
| :--- | :--- |
| **Specific** | Implement deep validation logic in backend MQTT and API triggers to prevent duplicate trigger configurations and double-firing actions for the same sensor. |
| **Measurable** | 100% rejection rate for duplicate configurations on same-sensor actions; verification tests showing zero double-fired actions on trigger logs. |
| **Achievable** | Utilize existing trigger schemas and insert validation filters inside the Vigil database controllers and MQTT routing layers. |
| **Relevant** | Prevents system performance degradation and operator alert fatigue caused by duplicate/double alerts. |
| **Time-Bound** | Code verification, trigger checks integration, and testing completed within 5 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#391: Duplicate Trigger Events Can Be Configured Without Warning**  
  * **Summary:** Fix UI/API layer to alert and block users from adding duplicate triggers for the same sensor.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#388: Prevent Creation of Duplicate Triggers for the Same Sensor**  
  * **Summary:** Code logic verification in the controller backend to reject duplicate payloads.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#390: Trigger Action is Not Working for "Trigger Event"**  
  * **Summary:** Resolve bug where "Trigger Event" type actions fail to execute downstream handlers.  
  * **Status:** New | **Assignee:** Unassigned
- [ ] **#389: Add a "Copy Trigger" Option for Other Sensors**  
  * **Summary:** Allow fast configuration by letting SIs copy existing triggers to secondary sensors.  
  * **Status:** New | **Assignee:** `@Niraj`

---

## 3. WeldSense UI/UX Defect Resolution [P1]

* **Owner:** `@Aakash`  
* **Duration:** 8 Days (Beta: O=5, M=8, P=11)  
* **Description:** Resolve defects in the WeldSense historical and live KP threshold graphs, ensuring accurate rendering of data. Fix log message formatting and improve map navigation when returning from detail panels.

### SMART KRA Definition

| Dimension | WeldSense UI/UX Defect Resolution KRA |
| :--- | :--- |
| **Specific** | Rectify graph plotting bugs, log message format inconsistencies, and navigation flow issues between historical graphs and the main Vigil map views. |
| **Measurable** | Properties panel displays live KP values in real-time, historical threshold graphs load correctly, and map locators highlight the correct sensor upon clicking. |
| **Achievable** | Modify UI charting libraries, add locator focus actions, and align logs with the standard SQL schema. |
| **Relevant** | Restores operators' ability to quickly pinpoint intrusion locations and inspect threshold trends during events. |
| **Time-Bound** | Complete all UI corrections and verify navigation scripts within 8 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#387: Add Option to View Live KP Values in the Sensor Properties Window**  
  * **Summary:** Real-time visual feedback of raw values (tilt, voltage, temperature) in properties UI.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#383: There is no option to view historical sensor data for KP thresholds**  
  * **Summary:** Implement threshold graphs in the properties view for historical trend auditing.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#384: There is no option to export logs from historical data view**  
  * **Summary:** Add csv/xlsx export capabilities directly from the historical graph panel.  
  * **Status:** New | **Assignee:** `@Niraj`
- [ ] **#349: W2: Difficulty identifying which sensor detected N-cut event when returning to Vigil map**  
  * **Summary:** Ensure map viewport focuses and highlights the triggering sensor after closing detail overlays.  
  * **Status:** In progress | **Assignee:** `@Niraj`
- [ ] **#348: W1: The log message format needs to follow the standard format (v3.1.15.12)**  
  * **Summary:** Standardize raw log strings to follow standard Vigil parsing syntax.  
  * **Status:** In progress | **Assignee:** `@Niraj`

---

## 4. Redundant Setup Physical Testing & Cut Simulation [P0]

* **Owner:** `@Krutan`  
* **Duration:** 7 Days (Beta: O=4, M=7, P=10)  
* **Description:** Use the redundant hardware setup to run extensive physical tests and cut simulations. Document results on test log sheets to verify channel redundancy functionality and resolve scanning issues.

### SMART KRA Definition

| Dimension | Redundant Setup Physical Testing & Cut Simulation KRA |
| :--- | :--- |
| **Specific** | Execute physical tests on the 4-redundant setup in the office using real-time cut simulation, ensuring channel redundancy operates as designed. |
| **Measurable** | Complete test logs showing a 100% detection rate under channel-1 and channel-2 failover scenarios; resolve channel scanning conflicts. |
| **Achievable** | Use the in-office demo kit setup, connectors, and physical cut simulation tools. |
| **Relevant** | Validates hardware channel failover logic which is critical for high-security client sites. |
| **Time-Bound** | Complete setup adjustments, testing scripts execution, and scan-bug resolution within 7 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#386: Redundant Setup – Sensor Scanning Issue**  
  * **Summary:** Channel-2 service must be manually stopped before scanning sensors to prevent cross-channel scan clashes.  
  * **Status:** New | **Assignee:** Unassigned
- [ ] **#202: Testing WeldSense redundant physical setup with cut simulation**  
  * **Summary:** Run a series of physical cuts to verify both channels trigger alarms correctly under active redundancy.  
  * **Status:** Ready for test | **Assignee:** TANAY ASH
- [ ] **#199: Request for WeldSense hardware for testing the Software**  
  * **Summary:** Procure/assemble hardware components required to finish the redundant lab setup.  
  * **Status:** Ready for test | **Assignee:** TANAY ASH
- [ ] **#296: Proposal for updated Cut Configurations**  
  * **Summary:** Refine Cut/Intrusion parameters based on physical testing findings.  
  * **Status:** In progress | **Assignee:** `@Niraj`
- [ ] **#200: Procurement of 5-pin moulded connectors with shielding**  
  * **Summary:** Source critical physical cabling components for redundant channel configurations.  
  * **Status:** Needs Info | **Assignee:** Tirtharaj Chatterjee
- [ ] **#287: Identify Abs tube for wiring routing for fence panel**  
  * **Summary:** Locate suitable tubing material for structural routing of fence panel wiring.  
  * **Status:** New | **Assignee:** Unassigned

---

## 5. WeldSense 7-Stage Handover & TPS Sign-off [P0]

* **Owner:** `@Niraj`  
* **Duration:** 7 Days (Beta: O=5, M=7, P=9)  
* **Description:** Guide the WeldSense system through the formal 7-stage HOTO process. Deliver tutorials, training sessions, assessments, and obtain signed acknowledgment from the TPS team.

### SMART KRA Definition

| Dimension | WeldSense 7-Stage Handover & TPS Sign-off KRA |
| :--- | :--- |
| **Specific** | Transfer WeldSense code and deployment knowledge to the Third-Party Solutions (TPS) team using the formal 7-stage PMP handover framework. |
| **Measurable** | Completion of all 7 phases: Developer Testing, Documentation, Tutorials, Training, Assessment, Handover, and written TPS Sign-off. |
| **Achievable** | Rely on compiled architecture guides, user training sessions, and system test sheets. |
| **Relevant** | Ensures the operational team can install, configure, and troubleshoot WeldSense without R&D dependencies. |
| **Time-Bound** | Complete training, conduct assessments, and obtain signed HOTO sheets within 7 days. |

### Mapped Tasks (Taiga Issues)
- [ ] **#197: Training for WeldSense, Liminal Kore, and Configurator code structure**  
  * **Summary:** Deliver technical code walkthroughs to engineering and support team members.  
  * **Status:** Needs Info | **Assignee:** `@Niraj`
